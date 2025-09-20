import scipy.stats as stats

def control_limits(mean, std_dev, confidence_percent):
    # Convert confidence percentage to proportion
    confidence_level = confidence_percent / 100

    # Get Z-score for the confidence level
    z_score = stats.norm.ppf(1 - (1 - confidence_level) / 2)

    # Calculate control limits
    ucl = mean + z_score * std_dev
    lcl = mean - z_score * std_dev

    # Print results
    print(f"Z-score for {confidence_percent}% confidence: {z_score:.4f}")
    print(f"Upper Control Limit (UCL): {ucl:.4f}")
    print(f"Lower Control Limit (LCL): {lcl:.4f}")

    return z_score, lcl, ucl

# Example usage:
mean = 5.476470588
std_dev = 0.606340882
confidence_percent = 99.7

z, lcl, ucl = control_limits(mean, std_dev, confidence_percent)
