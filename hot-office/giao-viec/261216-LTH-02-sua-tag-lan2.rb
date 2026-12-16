# 261216-LTH-02 – LẦN 2 (sau QC trả lại lần 1 + quyết định sếp "Bổ sung 11:04" trong hop/261216-hop-LTH.md)
# Chạy trong SketchUp qua MCP eval_ruby. Làm trên E:/00.WORK/02. HOT/LTH/161226 - LTH 21.1.skp (KHÔNG đụng 21.0).
#
# Thứ tự gọi:
#   1. HOT_LTH02B.tim_canh   – chạy trên BẢN SAO của 161226 - LTH 21.1.skb (bản lưu sau bước A lần 1,
#                              trước bước B) mở tạm ở %TEMP%; mô phỏng điều kiện fix_shared_edges lần 1,
#                              ghi danh sách cạnh (definition, persistent_id, tag cũ) ra JSON.
#                              Không mở 21.0, không ghi gì vào thư mục dự án.
#   2. mở lại 21.1 -> HOT_LTH02B.dem (trước) -> HOT_LTH02B.sua (1 operation) -> kiem_canh -> dem (sau) -> luu
# So tên tag bằng casecmp; đổi tên bằng layer.name= (không xoá-tạo).
require 'json'

module HOT_LTH02B
  PATH_MOI = 'E:/00.WORK/02. HOT/LTH/161226 - LTH 21.1.skp'
  JSON_CANH = File.join(ENV['TEMP'] || 'C:/Temp', 'LTH02_canh_fix_shared_edges.json')

  def self.m; Sketchup.active_model; end
  def self.fe?(e); e.is_a?(Sketchup::Face) || e.is_a?(Sketchup::Edge); end
  def self.tag(name); m.layers.to_a.find { |l| l.name.casecmp(name) == 0 }; end
  def self.ref_tags; m.layers.to_a.select { |l| l.folder && l.folder.name == 'REF' }; end
  def self.check_path!
    p = m.path.tr('\\', '/')
    raise "Model dang mo khong phai 21.1: #{p}" unless p.casecmp(PATH_MOI) == 0
  end
  def self.placed?(d, depth = 0)
    return false if depth > 30
    d.instances.any? { |i| i.parent.is_a?(Sketchup::Model) || placed?(i.parent, depth + 1) }
  end

  # ---------- 1. Trên bản sao .skb: cạnh mà fix_shared_edges lần 1 đã đặt về Untagged ----------
  # Điều kiện lần 1: cạnh không Untagged, không REF, có mặt kề khác tag; chỉ ở model.entities
  # và definition có mặt/cạnh mang tag (trừ REF) VÀ được đặt (definition không đặt bị bỏ qua).
  def self.tim_canh
    raise 'Phai chay tren ban sao .skb, khong phai 21.1' if m.path.tr('\\', '/').casecmp(PATH_MOI) == 0
    raise 'Khong chay tren 21.0' if m.path =~ /21\.0/
    l0 = m.layers[0]; ref = ref_tags
    out = []
    chon = lambda do |ents, dname|
      ents.grep(Sketchup::Edge).each do |e|
        next if e.layer == l0 || ref.include?(e.layer)
        next unless e.faces.any? { |f| f.layer != e.layer }
        out << { d: dname, pid: e.persistent_id, tag: e.layer.name }
      end
    end
    chon.call(m.entities, 'MODEL')
    fe_tag = 0
    m.definitions.reject(&:image?).each do |d|
      tagged = d.entities.select { |e| fe?(e) && e.layer != l0 && !ref.include?(e.layer) }
      fe_tag += tagged.size
      next if tagged.empty? || !placed?(d)
      chon.call(d.entities, d.name)
    end
    File.write(JSON_CANH, JSON.generate(out))
    by = Hash.new(0); out.each { |x| by[x[:tag]] += 1 }
    { path: m.path, fe_non_ref_tagged: fe_tag, canh: out.size, theo_tag: by, file: JSON_CANH }
  end

  # ---------- hiển thị theo scene ----------
  def self.hidden_in(page, layer)
    return false unless page.use_hidden_layers?
    return true if page.layers.include?(layer)
    hf = page.respond_to?(:layer_folders) ? (page.layer_folders || []) : []
    f = layer.folder
    while f
      return true if hf.include?(f)
      f = f.folder
    end
    false
  end

  # definition d có ít nhất 1 đường instance hiện được ở scene (tag các instance bật, không ẩn)
  def self.def_vis(d, page, memo, depth = 0)
    k = [d.object_id, page.name]
    return memo[k] if memo.key?(k)
    memo[k] = false
    return false if depth > 30
    v = d.instances.any? do |i|
      next false if i.hidden? || hidden_in(page, i.layer)
      p = i.parent
      p.is_a?(Sketchup::Model) || def_vis(p, page, memo, depth + 1)
    end
    memo[k] = v
  end

  # ---------- 2. Sửa trên 21.1 ----------
  RENAME = [
    ['Cửa - Khung',     'Cua - Khung'],
    ['Cửa - Kính',      'Cua - Kinh'],
    ['Cửa - Phụ kiện',  'Cua - Phu kien'],
    ['189 - Water in',  '189 - Water interior']
  ]
  # persistent_id lấy ở lần 1 / báo cáo 01; kiểm thêm tên definition và tag hiện tại
  def self.top(dname)
    m.entities.select { |e| (e.is_a?(Sketchup::Group) || e.is_a?(Sketchup::ComponentInstance)) &&
      (e.definition.name == dname || e.name == dname || "#{e.definition.name} - #{e.name}" == dname) }
  end

  def self.dat_tag(list, tn, r, tu = nil)
    tl = tag(tn)
    if tl.nil?
      tl = m.layers.add(tn); r[:created] << tn
    end
    list.each do |e|
      if tu && e.layer.name.casecmp(tu) != 0 then r[:skip] << "#{e.definition.name} dang o #{e.layer.name}"; next; end
      cu = e.layer.name
      e.layer = tl
      r[:tagged] << "#{e.definition.name}: #{cu} => #{tl.name}"
    end
  end

  def self.sua
    check_path!
    r = { renamed: [], created: [], tagged: [], skip: [] }
    l0 = m.layers[0]
    m.start_operation('LTH02 lan 2 - sua loi QC + quyet dinh sep', true)
    begin
      RENAME.each do |old, new|
        l = tag(old)
        if l.nil? then r[:skip] << "khong thay #{old}"; next; end
        c = tag(new)
        if c && c != l then r[:skip] << "trung ten #{new}"; next; end
        l.name = new; r[:renamed] << "#{old} => #{new}"
      end
      dat_tag(top('Group#53'), '930 - GRID 3000', r, '900 - GRID')                 # lỗi QC 1
      dat_tag(top('CABIN TACH - san tang 1'), '014 - 1ST finished', r, '019 - 1ST floor') # câu 3
      dat_tag(top('ĐỊNH VỊ TRỤC').select { |e| e.layer == l0 }, '201 - Axis', r)  # câu 4
      dat_tag(top('Component#445 - BAN TACH TANG').select { |e| e.layer == l0 }, '020 - 2ND', r) # câu 5
      dat_tag(top('Group#134').select { |e| e.layer == l0 }, '001 - GROUND', r)   # câu 6
      dat_tag((top('Group#65') + top('Component#414')).select { |e| e.layer == l0 }, '990 - HIDE', r) # câu 7
      m.commit_operation
    rescue => ex
      m.abort_operation
      r[:error] = "#{ex.class}: #{ex.message}"
    end
    r
  end

  # ---------- 3. Kiểm cạnh fix_shared_edges trên 21.1 (sau khi sửa) ----------
  TAG_MOI = { '189 - Water in' => '189 - Water interior', 'Cửa - Khung' => 'Cua - Khung',
              'Cửa - Kính' => 'Cua - Kinh', 'Cửa - Phụ kiện' => 'Cua - Phu kien' }
  def self.kiem_canh
    check_path!
    ds = JSON.parse(File.read(JSON_CANH))
    want = {}; ds.each { |x| want[x['pid']] = x }
    found = {}
    ([['MODEL', m.entities]] + m.definitions.reject(&:image?).map { |d| [d, d.entities] }).each do |d, ents|
      ents.grep(Sketchup::Edge).each { |e| found[e.persistent_id] = [d, e] if want.key?(e.persistent_id) }
    end
    l0 = m.layers[0]
    pages = m.pages.to_a; memo = {}
    by = Hash.new { |h, k| h[k] = { canh: 0, khong_thay: 0, khong_con_untagged: 0, hien_moi: Hash.new(0) } }
    ds.each do |x|
      t = x['tag']; b = by[t]; b[:canh] += 1
      d, e = found[x['pid']]
      if e.nil? then b[:khong_thay] += 1; next; end
      if e.layer != l0 then b[:khong_con_untagged] += 1; next; end
      lt = tag(TAG_MOI[t] || t)
      pages.each do |pg|
        old_hidden = lt ? hidden_in(pg, lt) : true
        next unless old_hidden
        next if e.hidden?
        vis = d == 'MODEL' ? true : def_vis(d, pg, memo)
        b[:hien_moi][pg.name] += 1 if vis
      end
    end
    by
  end

  # ---------- đếm (giống lần 1) ----------
  def self.dem
    l0 = m.layers[0]; ref = ref_tags
    fe = Hash.new(0)
    ([m.entities] + m.definitions.reject(&:image?).map(&:entities)).each { |ents| ents.each { |e| fe[e.layer.name] += 1 if fe?(e) && e.layer != l0 } }
    top = m.entities.select { |e| e.is_a?(Sketchup::Group) || e.is_a?(Sketchup::ComponentInstance) }
    un = top.select { |e| e.layer == l0 }
    fe_ref = fe.select { |k, _| ref.any? { |l| l.name == k } }.values.sum
    { tags: m.layers.size - 1, top: top.size, untag_top: un.size, untag_list: un.map { |e| e.definition.name },
      fe_on_tag: fe.values.sum, fe_ref: fe_ref, fe_non_ref: fe.reject { |k, _| ref.any? { |l| l.name == k } } }
  end

  # lưới Group#53: hiện ở scene nào
  def self.scene_hien(dname)
    e = top(dname).first or return nil
    m.pages.each_with_index.select { |pg, _| !e.hidden? && !hidden_in(pg, e.layer) }.map { |_, i| i + 1 }
  end

  def self.luu
    check_path!
    ok = m.save(PATH_MOI)
    { saved: ok, path: m.path, modified: m.modified? }
  end
end

