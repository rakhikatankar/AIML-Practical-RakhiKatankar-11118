p_disease = 0.01
p_positive = 0.99
p_positive_given_no = 0.05

p_no = 1 - p_disease

p_test = (p_positive * p_disease +
          p_positive_given_no * p_no)

posterior = (p_positive * p_disease) / p_test

print("Prior:", p_disease)
print("Conditional:", p_positive)
print("Posterior:", round(posterior, 4))
