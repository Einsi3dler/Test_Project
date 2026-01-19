# r/cv_calc.R

# Read CSV from standard input
df <- read.csv(file("stdin"), row.names = 1, check.names = FALSE)

# Compute coefficient of variation per feature (row-wise)
cv_values <- apply(df, 1, function(x) {
  mu <- mean(x, na.rm = TRUE)
  sigma <- sd(x, na.rm = TRUE)

  if (mu == 0) {
    return(NA)
  } else {
    return(sigma / mu)
  }
})

# Output result as CSV to standard output
out <- data.frame(CV = cv_values)
write.csv(out, stdout())


