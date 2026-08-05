############################################################
# NeuroTwin
# Figure Module 1
# Figure 1 : Volcano Plot
############################################################

cat("NeuroTwin Figure Module 1 started...\n")

#############################
# Libraries
#############################

library(ggplot2)
library(ggrepel)

#############################
# Paths
#############################

ROOT <- getwd()

RESULTS <- file.path(ROOT, "results")

FIGURES <- file.path(ROOT, "results", "figures")

dir.create(FIGURES, recursive = TRUE, showWarnings = FALSE)

#############################
# Theme
#############################

theme_neuro <- function(){

    theme_bw(base_size = 14) +

        theme(

            plot.title = element_text(
                size = 16,
                face = "bold",
                hjust = 0.5
            ),

            plot.subtitle = element_text(
                size = 12,
                hjust = 0.5
            ),

            axis.title = element_text(
                face = "bold",
                size = 14
            ),

            axis.text = element_text(size = 12),

            legend.position = "right",

            panel.grid = element_blank()

        )

}

#############################
# Save Function
#############################

save_all <- function(plot, name){

    ggsave(
        filename = file.path(FIGURES,
                             paste0(name, ".png")),
        plot = plot,
        width = 8,
        height = 6,
        dpi = 600
    )

    ggsave(
        filename = file.path(FIGURES,
                             paste0(name, ".pdf")),
        plot = plot,
        width = 8,
        height = 6
    )

    cat(name, "saved\n")

}

############################################################
# Figure 1
############################################################

plot_volcano <- function(){

    cat("Creating Volcano Plot...\n")

    deg <- read.csv(
        file.path(
            RESULTS,
            "deseq2",
            "AD_vs_Old.csv"
        ),
        row.names = 1
    )

    deg$Gene <- rownames(deg)

    deg$Significance <- "Not Significant"

    deg$Significance[
        deg$padj < 0.05 &
        deg$log2FoldChange > 1
    ] <- "Up"

    deg$Significance[
        deg$padj < 0.05 &
        deg$log2FoldChange < -1
    ] <- "Down"

    deg$minusLog10Padj <- -log10(deg$padj)

    up_count <- sum(deg$Significance == "Up")

    down_count <- sum(deg$Significance == "Down")

    labels <- deg[deg$Significance != "Not Significant", ]
    labels <- labels[order(labels$padj), ]
    labels <- head(labels, 12)

    p <- ggplot(
        deg,
        aes(
            x = log2FoldChange,
            y = minusLog10Padj,
            colour = Significance
        )
    ) +

        geom_point(
            alpha = 0.7,
            size = 2
        ) +

        geom_vline(
            xintercept = c(-1, 1),
            linetype = "dashed"
        ) +

        geom_hline(
            yintercept = -log10(0.05),
            linetype = "dashed"
        ) +

        scale_colour_manual(
            values = c(
                "Up" = "#D73027",
                "Down" = "#4575B4",
                "Not Significant" = "grey75"
            )
        ) +

        geom_text_repel(
            data = labels,
            aes(label = Gene),
            size = 3.5,
            max.overlaps = 12,
            box.padding = 0.4,
            segment.alpha = 0.5,
            show.legend = FALSE
        ) +

        labs(
            title = "Differential Expression Analysis",
            subtitle = paste0(
                "AD vs Old   |   Upregulated: ",
                up_count,
                "   Downregulated: ",
                down_count
            ),
            x = expression(log[2]~Fold~Change),
            y = expression(-log[10]~Adjusted~P),
            colour = ""
        ) +

        theme_neuro()

    save_all(
        p,
        "Figure1_Volcano"
    )

}

#############################
# Run
#############################

plot_volcano()

plot_show()
cat("Module 1 completed successfully.\n")
