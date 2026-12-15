# encoding: UTF-8
# HOT – phối cảnh KIỂM TRA cách chia khung (quy tắc tag 4.5): khung chính ĐỎ, khung phụ XANH 50%,
# mái tầng 1 CAM, móng bê tông XÁM ĐẬM, đà kiềng / dầm bê tông XÁM NHẠT. Ẩn mọi thứ không phải kết cấu.
# Chạy trong 1 operation rồi abort để model không đổi. LƯU Ý: xuất ảnh trong operation có lúc làm abort mất tác dụng
# (khối ẩn / vật liệu tạm còn lại) -> CHỈ chạy trên bản copy TEST, chạy xong mở lại file, KHÔNG lưu đè.
#
# Dùng:  load '.../hot_tag_khung.rb'; load '.../hot_khung3d.rb'
#        HotKhung3D.run('D:/xuat/khung3d')     # ra 3 ảnh PNG 3200x2000
module HotKhung3D
  MAIN = [[150, 300], [100, 100]]       # tiết diện khung chính (mm) – sửa theo công trình
  def self.run(out_dir)
    m = Sketchup.active_model; v = m.active_view; ro = m.rendering_options
    Dir.mkdir(out_dir) unless File.directory?(out_dir)
    cam0 = v.camera; sp0 = m.entities.active_section_plane
    rk = %w[RenderMode Texture EdgeDisplayMode DrawSilhouettes]; ro0 = rk.map { |k| [k, ro[k]] }; sh0 = m.shadow_info['DisplayShadows']
    out = []; cnt = Hash.new(0); tk = HotTagKhung
    m.start_operation('tmp khung 3d', true)
    begin
      mk = ->(n, rgb, a = 1.0) { x = m.materials.add(n); x.color = Sketchup::Color.new(*rgb); x.alpha = a; x }
      red = mk.('tmp KHUNG CHINH', [220, 30, 30]); blu = mk.('tmp KHUNG PHU', [40, 110, 230], 0.5)
      ora = mk.('tmp MAI T1', [255, 150, 0]); cg = mk.('tmp MONG BT', [120, 120, 120]); cd = mk.('tmp DAM BT', [200, 200, 200])
      m.layers.each { |l| l.visible = !(l.name =~ /\A(9\d\d|16[24]|20\d|210) /) }
      paint = lambda do |e, mat|
        e.make_unique if e.definition.instances.size > 1; e.material = mat
        e.definition.entities.grep(Sketchup::Face).each { |f| f.material = mat; f.back_material = mat }
      end
      walk = lambda do |ents, tr, on, roof, bt|
        ents.to_a.each do |e|
          unless e.respond_to?(:definition)
            e.hidden = true if e.respond_to?(:hidden=) && !e.is_a?(Sketchup::SectionPlane); next
          end
          inn = on || e.layer.name =~ tk::RE_STEEL_TAG; rf = roof || e.layer.name =~ /\A10[0-4] /
          b = bt || (e.layer.name =~ /\A(313|003) / ? :dam : (e.layer.name =~ /\A3[01]\d / ? :mong : nil))
          if b
            if tk.leaf?(e.definition) then cnt[b == :dam ? 'ĐÀ / DẦM BT' : 'MÓNG BT'] += 1; paint.(e, b == :dam ? cd : cg)
            else e.make_unique if e.definition.instances.size > 1; walk.(e.definition.entities, tr * e.transformation, inn, rf, b) end
            next
          end
          if tk.leaf?(e.definition)
            fm = e.material || e.definition.entities.grep(Sketchup::Face).map(&:material).compact.first
            unless inn || (fm && tk::STEEL_MATS.include?(fm.name)) then e.hidden = true; next end
            t = tr * e.transformation; bb = e.definition.bounds; z0 = [bb.min, bb.max].map { |p| p.transform(t).z }.min.to_mm
            s = tk.sect(e, tr); ax = tk.axis(e, tr); slope = ax && ax.z.abs > 0.05 && ax.z.abs < 0.95
            k, mat = if (rf || slope || (s && s[1] > 400)) && z0 <= tk::ROOF1_ZMAX then ['MÁI T1', ora]
                     elsif rf || slope then ['MÁI TẦNG TRÊN (khung chính)', red]
                     elsif s && MAIN.include?(s) then ['CHÍNH', red]
                     else ['PHỤ', blu] end
            cnt["#{k} #{s ? s.join('x') : '?'}"] += 1; paint.(e, mat)
          else
            e.make_unique if e.definition.instances.size > 1; walk.(e.definition.entities, tr * e.transformation, inn, rf, nil)
          end
        end
      end
      walk.(m.entities, Geom::Transformation.new, false, false, nil)
      ro['RenderMode'] = 2; ro['Texture'] = false; ro['EdgeDisplayMode'] = 1; ro['DrawSilhouettes'] = false
      m.shadow_info['DisplayShadows'] = false; m.entities.active_section_plane = nil
      bb = m.bounds; c = bb.center
      [['1_truoc_trai', [-1, -1.1, 0.75]], ['2_sau_phai', [1, 1.1, 0.75]], ['3_tren_xuong', [-0.35, -0.6, 1.6]]].each do |nm, d|
        dv = Geom::Vector3d.new(*d); dv.normalize!
        cam = Sketchup::Camera.new(c.offset(dv, bb.diagonal * 1.4), c, Geom::Vector3d.new(0, 0, 1)); cam.perspective = true; cam.fov = 30
        v.camera = cam; v.zoom_extents
        f = File.join(out_dir, "KHUNG_#{nm}.png"); v.write_image(filename: f, width: 3200, height: 2000, antialias: true); out << f
      end
    ensure
      m.abort_operation
      # write_image / đổi camera có thể chốt một phần operation -> tự trả lại trạng thái hiển thị
      v.camera = cam0; ro0.each { |k, x| ro[k] = x }; m.shadow_info['DisplayShadows'] = sh0
      (m.entities.active_section_plane = sp0) rescue nil
    end
    cnt.sort_by { |k, n| -n }.map { |k, n| "#{n}x #{k}" }.join("\n") + "\n" + out.join("\n")
  end
end
