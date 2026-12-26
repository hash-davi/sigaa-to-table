#import "./src/paths.typ": stamps_path, class_data_path
#import "./src/font.typ": chosen_font
#import "./src/variables.typ": jsontable, stampsjson

#set text(font: chosen_font, size: 10pt) // Set page global font
#set page(margin: 1.5cm) // Set page global margin value

#let class_info = json(class_data_path + jsontable) // Get class info from json

#let n_to_day(n) = {
  (
    "Domingo",
    "Segunda-feira",
    "Terça-feira",
    "Quarta-feira",
    "Quinta-feira",
    "Sexta-feira",
    "Sábado",
  ).at(n)
}

// Associate the class title to its date and time in the table
#let time_stamps = json(stamps_path + stampsjson).map(h => {
  (
    h,
    ..range(1, 7).map(n => {
      for class in class_info {
        if (
          n_to_day(n) in class.at("days_week") and h in class.at("times")
        ) {
          let background_color = rgb(class.at("bg"))
          let content_color = rgb(class.at("fg"))

          table.cell(
            text(class.at("title"), fill: content_color),
            fill: background_color,
          )
        }
      }
    }),
  )
})

// #panic(repr(time_stamps))

// Change font strength in header and key cells
#show table.cell: cell => {
  if cell.x == 0 or cell.y == 0 {
    strong(cell)
  } else {
    cell
  }
}

// #align(center)[= Aulas]

#table(
  columns: (1.2fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr),
  align: center + horizon,
  // Centralizes cell's content vertical and horizontally
  table.header(
    [Horários],
    [Segunda-feira],
    [Terça-feira],
    [Quarta-feira],
    [Quinta-feira],
    [Sexta-feira],
    [Sábado],
  ),
  fill: (x, y) => {
    if x == 0 or y == 0 {
      blue.lighten(70%)
    } else {
      white
    }
  },
  ..time_stamps.flatten(),
)
