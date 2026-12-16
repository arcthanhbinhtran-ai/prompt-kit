# 261216-LTH-02 – sửa tag model LTH (21.0 -> 21.1) theo biên bản hop/261216-hop-LTH.md
# Chạy trong SketchUp (Ruby Console / MCP eval_ruby) trên bản ĐÃ Save As:
#   E:/00.WORK/02. HOT/LTH/161226 - LTH 21.1.skp
# Thứ tự gọi: HOT_LTH02.dem (trước) -> step_a -> step_b -> dem (sau) -> luu
# Mỗi bước là 1 operation (Undo được). Không xoá tag còn đối tượng. So tên bằng casecmp.
require 'json'

module HOT_LTH02
  PATH_MOI = 'E:/00.WORK/02. HOT/LTH/161226 - LTH 21.1.skp'

  # ---- tiện ích ----
  def self.m; Sketchup.active_model; end
  def self.fe?(e); e.is_a?(Sketchup::Face) || e.is_a?(Sketchup::Edge); end
  def self.tag(name); m.layers.to_a.find { |l| l.name.casecmp(name) == 0 }; end
  def self.check_path!
    p = m.path.tr('\\', '/')
    raise "Model dang mo khong phai 21.1: #{p}" unless p.casecmp(PATH_MOI) == 0
  end
  def self.ref_tags; m.layers.to_a.select { |l| l.folder && l.folder.name == 'REF' }; end

  # entity dùng tag (model.entities + mỗi definition 1 lần)
  def self.users(layer)
    n = 0
    m.entities.each { |e| n += 1 if e.respond_to?(:layer) && e.layer == layer }
    m.definitions.each { |d| d.entities.each { |e| n += 1 if e.respond_to?(:layer) && e.layer == layer } }
    n
  end

  # ---- phép đếm giống báo cáo 01 ----
  def self.dem
    l0 = m.layers[0]
    ref = ref_tags
    fe = Hash.new(0)
    ctx = [m.entities] + m.definitions.reject(&:image?).map(&:entities)
    ctx.each { |ents| ents.each { |e| fe[e.layer.name] += 1 if fe?(e) && e.layer != l0 } }
    top = m.entities.select { |e| e.is_a?(Sketchup::Group) || e.is_a?(Sketchup::ComponentInstance) }
    un = top.select { |e| e.layer == l0 }
    fe_ref = fe.select { |k, _| ref.any? { |l| l.name == k } }.values.sum
    { path: m.path, tags: m.layers.size - 1, top: top.size, untag_top: un.size,
      untag_list: un.map { |e| e.definition.name },
      fe_on_tag: fe.values.sum, fe_ref: fe_ref, fe_non_ref: fe.values.sum - fe_ref,
      fe_by_tag: fe.reject { |k, _| ref.any? { |l| l.name == k } } }
  end

  # ---- BƯỚC A: tên tag, tag khung, Tag/Tag1/HIDE, 990.1, 19 group cấp ngoài ----
  RENAME = [
    ['041 - WATER IN',          '189 - Water in'],      # mục 1
    ['300 - FOUNDATION',        '300 - STRUCTURE'],     # mục 3 (đổi tên, không xoá-tạo)
    ['310 - MÓNG',              '310 - FOUNDATION'],    # mục 3: tag cha móng, số tròn -> VIẾT HOA, không dấu
    ['301 - móng option 1',     '301 - Mong option 1'], # mục 2: tag con chữ đầu hoa, không dấu
    ['311 - móng đơn',          '311 - Mong don'],
    ['312 - móng kim cương',    '312 - Mong kim cuong'],
    ['313 - đà kiềng',          '313 - Da kieng'],
    ['170.1 - downlight 3w',    '170.1 - Downlight 3w'],
    ['170.2 - downlight 1w',    '170.2 - Downlight 1w'],
    ['170.3 - pendant 1',       '170.3 - Pendant 1'],
    ['170.4 - pendant 2',       '170.4 - Pendant 2'],
    ['170.5 - ceilingfanlight', '170.5 - Ceilingfanlight'],
    ['170.6 - led furniture',   '170.6 - Led furniture'],
    ['170.7 - gimbaldownlight 3w', '170.7 - Gimbaldownlight 3w'],
    ['170.8 - readinglight',    '170.8 - Readinglight'],
    ['170.9 - downlight 6w',    '170.9 - Downlight 6w'],
    ['170.10 - solar light',    '170.10 - Solar light'],
    ['170.11 - walllight',      '170.11 - Walllight'],
    ['170.12 - gimbaldownlight 1w', '170.12 - Gimbaldownlight 1w'],
    ['170.13 - ledmirror light', '170.13 - Ledmirror light']
  ]
  NEW_TAGS = ['014 - 1ST finished', '024 - 2ND finished', '034 - 3RD finished',
              '044 - 4TH finished', '154 - 2D furniture', '156 - 2D sanitary'] # mục 7 + 4.7
  # 19 group/component cấp ngoài Untagged: persistent_id => [tên definition, tag đích]
  TOP_TAG = {
    16329768 => ['Component#336', '320 - STEEL FRAME'],  # CABIN TACH - khung thep tang 1 (nhiều tiết diện -> tag nhóm 320)
    27110706 => ['Component#150', '320 - STEEL FRAME'],  # khung thép (con trên 320 + thanh 50x100)
    16329771 => ['Group#2313',    '102 - Roof frame'],   # CABIN TACH - khung mai
    16322175 => ['Group#355',     '180 - MEP'],          # CABIN - MEP
    16329769 => ['Component#440', '019 - 1ST floor'],    # CABIN TACH - san tang 1
    2551885  => ['Sumele',        '995 - HUMAN'],        # người (vật liệu Sumele_Skin/Hair, cao 1650)
    3926195  => ['Group#53',      '900 - GRID'],         # chứa 544 nét trên 930 - GRID 3000
    2556321  => ['Group#538',     '990 - HIDE']          # 20 mặt/cạnh bên trong đều trên 990 - HIDE -> tag group, mặt/cạnh về Untagged
  }

  def self.step_a
    check_path!
    r = { renamed: [], created: [], moved: {}, deleted: [], tagged: [], skip: [] }
    m.start_operation('LTH02 A - sua ten tag', true)
    begin
      RENAME.each do |old, new|
        l = tag(old)
        if l.nil? then r[:skip] << "khong thay #{old}"; next; end
        c = tag(new)
        if c && c != l then r[:skip] << "trung ten #{new}"; next; end
        l.name = new
        r[:renamed] << new
      end
      NEW_TAGS.each do |n|
        next if tag(n)
        m.layers.add(n); r[:created] << n
      end
      l0 = m.layers[0]
      # Tag: 35 mặt/cạnh của "Gương cố định" -> Untagged (Tag đang bật ở mọi scene, giữ nguyên hiển thị)
      t = tag('Tag'); n = 0
      if t
        m.definitions.each { |d| d.entities.each { |e| (e.layer = l0; n += 1) if fe?(e) && e.layer == t } }
        m.entities.each { |e| (e.layer = l0; n += 1) if fe?(e) && e.layer == t }
      end
      r[:moved]['Tag->Untagged'] = n
      # HIDE -> 990 - HIDE
      h = tag('HIDE'); h9 = tag('990 - HIDE'); n = 0
      if h && h9
        m.definitions.each { |d| d.entities.each { |e| (e.layer = h9; n += 1) if e.respond_to?(:layer) && e.layer == h } }
        m.entities.each { |e| (e.layer = h9; n += 1) if e.respond_to?(:layer) && e.layer == h }
      end
      r[:moved]['HIDE->990 - HIDE'] = n
      # 19 group/component cấp ngoài
      TOP_TAG.each do |pid, (dn, tn)|
        e = m.entities.find { |x| x.respond_to?(:persistent_id) && x.persistent_id == pid }
        if e.nil? || e.definition.name != dn || e.layer != l0 then r[:skip] << "top #{dn}"; next; end
        tl = tag(tn); if tl.nil? then r[:skip] << "thieu tag #{tn}"; next; end
        if dn == 'Group#538' # mặt/cạnh bên trong đang trên 990 -> về Untagged, group mang 990
          e.definition.entities.each { |x| x.layer = l0 if fe?(x) && x.layer == tl }
        end
        e.layer = tl
        r[:tagged] << "#{dn}=>#{tn}"
      end
      # xoá tag rỗng (kiểm lại số đối tượng = 0 trước khi xoá)
      ['990.1 - extra bedroom later', 'Tag', 'Tag1', 'HIDE'].each do |n2|
        l = tag(n2); next unless l
        u = users(l)
        if u > 0 then r[:skip] << "#{n2} con #{u} doi tuong, khong xoa"; next; end
        m.layers.remove(l, false); r[:deleted] << n2
      end
      f = m.layers.folders.find { |x| x.name == 'ZZ - TAG THUA' }
      if f && f.layers.empty? && f.folders.empty?
        m.layers.remove_folder(f); r[:deleted] << 'folder ZZ - TAG THUA'
      end
      m.commit_operation
    rescue => ex
      m.abort_operation
      r[:error] = "#{ex.class}: #{ex.message}"
    end
    r
  end

  # ---- BƯỚC B: bọc mặt/cạnh nằm trên tag (trừ REF) vào group mang đúng tag ----
  # Bọc trong đúng ngữ cảnh: đặt active_path tới 1 instance của definition rồi add_group
  # (add_group với entities ngoài active context có thể làm SketchUp crash).
  # Tìm đường instance từ model xuống definition d (bỏ qua nhánh nằm trong definition không được đặt)
  def self.path_to_def(d, depth = 0)
    return nil if depth > 30
    d.instances.each do |i|
      p = i.parent
      return [i] if p.is_a?(Sketchup::Model)
      up = path_to_def(p, depth + 1)
      return up + [i] if up
    end
    nil
  end
  def self.path_to(inst); path_to_def(inst.definition); end

  # Cạnh mang tag nhưng là biên của mặt khác tag (mặt Untagged ở ngoài) thì không bọc được
  # (add_group để lại bản sao cạnh bên ngoài, vẫn mang tag) -> đặt cạnh đó về Untagged.
  def self.fix_shared_edges(ents, l0, ref)
    n = 0
    ents.grep(Sketchup::Edge).each do |e|
      next if e.layer == l0 || ref.include?(e.layer)
      if e.faces.any? { |f| f.layer != e.layer }
        e.layer = l0; n += 1
      end
    end
    n
  end

  def self.wrap_in(ents, l0, ref)
    fix_shared_edges(ents, l0, ref)
    groups = Hash.new { |h, k| h[k] = [] }
    ents.each { |e| groups[e.layer] << e if fe?(e) && e.layer != l0 && !ref.include?(e.layer) }
    n = 0
    groups.each do |layer, list|
      faces = list.grep(Sketchup::Face)
      set = (list + faces.flat_map(&:edges)).uniq
      g = ents.add_group(set)
      g.layer = layer
      g.definition.entities.each { |x| x.layer = l0 if fe?(x) }
      n += list.size
    end
    n
  end

  def self.step_b
    check_path!
    l0 = m.layers[0]; ref = ref_tags
    r = { wrapped: Hash.new(0), groups: 0, skip: [] }
    m.start_operation('LTH02 B - boc mat/canh tren tag', true)
    begin
      # cấp ngoài cùng
      n = wrap_in(m.entities, l0, ref)
      r[:wrapped]['MODEL'] += n if n > 0
      defs = m.definitions.reject(&:image?).select { |d| d.entities.any? { |e| fe?(e) && e.layer != l0 && !ref.include?(e.layer) } }
      defs.each do |d|
        inst = d.instances.first
        path = inst && path_to(inst)
        if path.nil? then r[:skip] << d.name; next; end
        m.active_path = path
        n = wrap_in(m.active_entities, l0, ref)
        m.active_path = nil
        r[:wrapped][d.name] += n
      end
      m.commit_operation
    rescue => ex
      m.active_path = nil rescue nil
      m.abort_operation
      r[:error] = "#{ex.class}: #{ex.message}"
    end
    r[:groups] = r[:wrapped].size
    r
  end

  def self.luu
    check_path!
    ok = m.save(PATH_MOI)
    { saved: ok, path: m.path, modified: m.modified? }
  end
end
