# Check of the fixed-clock Student-only current criterion

Date: 2026-11-02. Author: `/root`.
Status: the new FSC7 upper-payment step reconstructs; no Student shear
bound is supplied by this check.

Read FSC1--7, RFS6, and GHC1--4 together. RFS6 explicitly defines
L_a^D as a COMMON extra-Gaussian entropy loss of the actual terminal-Doob
pair with its prior held fixed during that extra heat interpolation.
It is not the incoming Palm-prior Bregman. PSR supplies the same
bounded-remainder comparison for the full-phase Student family with
fixed master clock and S comparable to ell^(3/2).

The exact signs are Q_G=P_A-P_phys and
E Q_G=L_tilt^D-L_v^D+e, with integral|e|<=C/h. Both common losses are
nonnegative. Therefore

    E P_G=-E Q_G <= L_v^D+|e|.

The fixed Student velocity score, preserved by any additional common
Gaussian convolution, gives relative vertical Fisher at most C N/R^2.
Integrating de Bruijn from covariance0 to tau q theta theta^T yields
0<=L_q^vertical<=C tau q N/R^2. The conditional recent mass is bounded
by the actual bounded birth rate, and the fixed master clock has finite
first q moment. Thus integral E P_G<=C_(R,T)+C/h.

This is a signed upper bound only. It neither bounds |P_G| nor discards
the incoming Palm-prior term, which remains separately paid by PRV.
It verifies that a signed C/h bound for the Student shear current alone
would suffice even with fixed upper q cutoff. SGC's natural-cutoff
square-completion estimate remains a stronger, vanishing Gaussian upper
payment, but is unnecessary for this particular sufficient criterion.
