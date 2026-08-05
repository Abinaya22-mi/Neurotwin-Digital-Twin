library(ggplot2)

theme_neuro <- function() {

theme_bw(base_size = 14) +

theme(

panel.grid = element_blank(),

plot.title = element_text(
face = "bold",
size = 18,
hjust = 0.5
),

axis.title = element_text(face = "bold"),

legend.position = "right"

)

}
