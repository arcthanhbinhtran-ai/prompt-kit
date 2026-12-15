# encoding: UTF-8
# HOT – gắn tag khung thép THEO TIẾT DIỆN (quy tắc tag 4.5, 07/12/2026)
#   khung chính 100x100 (cả thanh mái các tầng trên) -> 321 - Main frame 100x100
#   khung phụ: 331 - Sub frame 50x100 · 332 - Sub frame 45x80 · 333 - Sub frame 25x50 · 334 - Sub frame 60x60
#   mái tầng 1 (xương mái + bản mã, thanh dốc, thấp hơn ROOF1_ZMAX) -> 102 - Roof frame
# Gắn ở mức TỪNG THANH (component lá); nhóm cha (0X7, 102, 103…) giữ nguyên.
# Thanh thép đang Untagged cũng được gắn nếu vật liệu nằm trong STEEL_MATS.
# Bê tông (tag 300–319, 003) bỏ qua.
#
# Dùng (Ruby Console):
#   load '.../hot_tag_khung.rb'
#   HotTagKhung.run            # đếm thử, không đổi model
#   HotTagKhung.run(true)      # gắn thật – 1 operation, Ctrl+Z để bỏ
# Sửa phần CẤU HÌNH cho từng công trình. Lưu .skp trước khi chạy thật.
module HotTagKhung
  # ---------- CẤU HÌNH ----------
  MAP = { [100, 100] => '321 - Main frame 100x100', [50, 100] => '331 - Sub frame 50x100', [45, 80] => '332 - Sub frame 45x80',
          [25, 50] => '333 - Sub frame 25x50', [60, 60] => '334 - Sub frame 60x60' }      # tiết diện (mm, làm tròn 5, nhỏ trước)
  ROOF1 = '102 - Roof frame'
  ROOF1_ZMAX = 12500                 # mm – thanh mái có đáy thấp hơn mức này tính là mái tầng 1 (đặt theo cao độ công trình)
  RE_STEEL_TAG = /\A(00[23]|0[1-9]7|10[234]|3[2-9]\d) /i          # tag chứa thép
  RE_CONCRETE = /\A(3[01]\d|003) /                                 # bê tông – bỏ qua
  STEEL_MATS = ['Metal2', 'Steel']   # tên vật liệu thép của thanh để Untagged – soát trong model rồi sửa
  ROUND = 5
  # ------------------------------

  def self.leaf?(d) d.entities.none? { |x| x.respond_to?(:definition) } end

  # tiết diện thật (toạ độ thế giới, tính cả scale): [nhỏ, lớn] mm
  def self.sect(e, tr)
    es = e.definition.entities.grep(Sketchup::Edge); return nil if es.empty?
    t = tr * e.transformation
    seg = es.map { |x| [x.start.position.transform(t), x.end.position.transform(t)] }
    l = seg.max_by { |a, b| a.distance(b) }; dv = (l[1] - l[0]).normalize
    pe = seg.select { |a, b| v = b - a; v.length > 0.1 && v.normalize.dot(dv).abs < 0.01 }.max_by { |a, b| a.distance(b) }
    return nil unless pe
    u = (pe[1] - pe[0]).normalize; w = dv * u; w.normalize!
    ps = seg.flatten
    ext = ->(v) { a = ps.map { |p| p.x * v.x + p.y * v.y + p.z * v.z }; ((a.max - a.min).to_mm / ROUND).round * ROUND }
    [ext.(u), ext.(w)].sort
  end

  def self.axis(e, tr)
    es = e.definition.entities.grep(Sketchup::Edge); return nil if es.empty?
    t = tr * e.transformation; l = es.max_by(&:length); (l.end.position.transform(t) - l.start.position.transform(t)).normalize
  end

  def self.run(apply = false)
    m = Sketchup.active_model; ls = m.layers; plan = {}; cnt = Hash.new(0); odd = Hash.new(0)
    walk = lambda do |ents, tr, on, roof|
      ents.each do |e|
        next unless e.respond_to?(:definition)
        next if e.layer.name =~ RE_CONCRETE
        inn = on || e.layer.name =~ RE_STEEL_TAG; rf = roof || e.layer.name =~ /\A10[0-4] /
        if leaf?(e.definition)
          next if plan.key?(e)
          fm = e.material || e.definition.entities.grep(Sketchup::Face).map(&:material).compact.first
          next unless inn || (fm && STEEL_MATS.include?(fm.name))
          t = tr * e.transformation; bb = e.definition.bounds
          z0 = [bb.min, bb.max].map { |p| p.transform(t).z }.min.to_mm
          s = sect(e, tr); ax = axis(e, tr); slope = ax && ax.z.abs > 0.05 && ax.z.abs < 0.95
          tg = if (rf || slope || (s && s[1] > 400)) && z0 <= ROOF1_ZMAX then ROOF1   # bản mã mái (tấm lớn) cũng vào mái
               elsif s && MAP[s] then MAP[s]
               elsif rf || slope then MAP.values.first                                # thanh mái tầng trên = khung chính
               end
          if tg then plan[e] = tg; cnt[tg] += 1; cnt['  (trước đó Untagged)'] += 1 if e.layer == ls[0]
          else odd["#{s.inspect} tag=#{e.layer.name} #{e.definition.name}"] += 1 end
        else
          walk.(e.definition.entities, tr * e.transformation, inn, rf)
        end
      end
    end
    walk.(m.entities, Geom::Transformation.new, false, false)
    rep = cnt.sort.map { |k, n| "#{n}x #{k}" }.join("\n") + "\nKHÔNG XẾP ĐƯỢC (thêm vào MAP hoặc sửa tay):\n" +
          odd.sort_by { |k, n| -n }.map { |k, n| "#{n}x #{k}" }.join("\n")
    return "THỬ:\n" + rep unless apply
    m.start_operation('Gắn tag khung theo tiết diện', true)
    ls.add('320 - STEEL FRAME') unless ls.to_a.any? { |l| l.name.casecmp?('320 - STEEL FRAME') }
    (MAP.values + [ROOF1]).each { |n| ls.add(n) unless ls.to_a.any? { |l| l.name.casecmp?(n) } }   # tên tag không phân biệt hoa thường
    plan.each { |e, tg| e.layer = ls.to_a.find { |l| l.name.casecmp?(tg) } }
    m.commit_operation
    "ĐÃ GẮN:\n" + rep
  end
end
