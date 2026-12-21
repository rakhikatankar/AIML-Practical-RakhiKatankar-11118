P_B = 0.001
P_E = 0.002

P_A_B_E = 0.95
P_A_B_noE = 0.94
P_A_noB_E = 0.29
P_A_noB_noE = 0.001

P_A = (P_B*P_E*P_A_B_E +
       P_B*(1-P_E)*P_A_B_noE +
       (1-P_B)*P_E*P_A_noB_E +
       (1-P_B)*(1-P_E)*P_A_noB_noE)

print("Probability of Alarm:", round(P_A, 5))
