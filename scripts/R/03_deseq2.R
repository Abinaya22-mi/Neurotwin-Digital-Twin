############################################################
# Project : NeuroTwin
# Module  : 03 - Differential Expression Analysis
# Purpose : DESeq2 Analysis
# Author  : ABINAYA
############################################################

library(DESeq2)
library(readr)

#-----------------------------------------------------------
# Paths
#-----------------------------------------------------------

count_file <- "data/raw/GSE159699_summary_count.star.txt.gz"
meta_file  <- "data/metadata/sample_metadata.csv"

dir.create("results/deseq2",
           recursive = TRUE,
           showWarnings = FALSE)

#-----------------------------------------------------------
# Read Data
#-----------------------------------------------------------

counts <- read.delim(
    count_file,
    row.names = 1,
    check.names = FALSE
)

metadata <- read_csv(meta_file,
                     show_col_types = FALSE)

#-----------------------------------------------------------
# Match Sample Order
#-----------------------------------------------------------

metadata <- metadata[
    match(colnames(counts),
          metadata$Sample),
]

rownames(metadata) <- metadata$Sample

#-----------------------------------------------------------
# Filter Low Count Genes
#-----------------------------------------------------------

counts <- counts[
    rowSums(counts >= 10) >= 3,
]

#-----------------------------------------------------------
# DESeq2
#-----------------------------------------------------------

dds <- DESeqDataSetFromMatrix(
    countData = counts,
    colData = metadata,
    design = ~ Condition
)

dds <- DESeq(dds)

#-----------------------------------------------------------
# AD vs Old
#-----------------------------------------------------------

res <- results(
    dds,
    contrast = c("Condition","AD","Old")
)

res <- as.data.frame(res)

res <- res[order(res$padj), ]

write.csv(
    res,
    "results/deseq2/AD_vs_Old.csv"
)

#-----------------------------------------------------------
# Normalized Counts
#-----------------------------------------------------------

norm_counts <- counts(dds,
                      normalized = TRUE)

write.csv(
    norm_counts,
    "results/deseq2/normalized_counts.csv"
)

cat("\nAnalysis Finished\n")
cat("Genes:", nrow(res), "\n")

write.csv(
    norm_counts,
    "results/deseq2/normalized_counts.csv"
)

saveRDS(
    dds,
    file = "results/deseq2/dds.rds"
)

cat("\nAnalysis Finished\n")
