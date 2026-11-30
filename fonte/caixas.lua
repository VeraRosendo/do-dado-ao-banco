-- Transforma as caixas, falas dos personagens e destaques do texto-fonte
-- em HTML (site) ou em estilos do Word (docx).

local NOMES = { dado = "Dado", losangelo = "Losângelo", integra = "Dona Íntegra" }

local function tem(el, classe)
  for _, c in ipairs(el.classes) do
    if c == classe then return true end
  end
  return false
end

local function personagem(el)
  for k, _ in pairs(NOMES) do
    if tem(el, k) then return k end
  end
end

function Div(el)
  local docx = FORMAT:match("docx")

  if tem(el, "fala") then
    local p = personagem(el)
    local img = pandoc.Image({}, "imagens/rosto-" .. p .. ".png", "", { width = docx and "1.3cm" or "64" })
    local nome = pandoc.Strong(pandoc.Str(NOMES[p] .. ":"))
    if docx then
      local primeiro = el.content[1]
      local inl = { img, pandoc.Space(), nome, pandoc.Space() }
      for _, x in ipairs(primeiro.content) do table.insert(inl, x) end
      el.content[1] = pandoc.Para(inl)
      el.attributes["custom-style"] = "Fala"
      return el
    end
    local fala = pandoc.Div(el.content, pandoc.Attr("", { "texto" }))
    table.insert(fala.content, 1, pandoc.Para({ nome }))
    return pandoc.Div({ pandoc.Para({ img }), fala }, el.attr)
  end

  if tem(el, "gabarito") then
    if docx then
      el.attributes["custom-style"] = "Caixa"
      table.insert(el.content, 1, pandoc.Para({ pandoc.Strong(pandoc.Str("Gabarito")) }))
      return el
    end
    local abre = pandoc.RawBlock("html", '<details class="gabarito"><summary>Já tentei. Mostrar o gabarito</summary>')
    local fecha = pandoc.RawBlock("html", "</details>")
    local blocos = { abre }
    for _, b in ipairs(el.content) do table.insert(blocos, b) end
    table.insert(blocos, fecha)
    return blocos
  end

  if tem(el, "caixa") and docx then
    el.attributes["custom-style"] = tem(el, "pegadinha") and "Pegadinha" or "Caixa"
    return el
  end
end

function Span(el)
  if tem(el, "destaque") and FORMAT:match("docx") then
    el.attributes["custom-style"] = "Destaque"
    return el
  end
end
