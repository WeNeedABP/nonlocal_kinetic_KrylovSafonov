# Independent audit: the actual independent-amplitude wedge

Date: 2 November 2026. Auditor: `/root/entropy_gate`.
Candidate: `copy_independent_amplitude_and_true_wedge_budgets.md`,
blob `00fc07d6a6c2241bb925f5e116b475342fe3c754`.
Outcome: **NO_GAP_FOUND** in ASR1--8, with the precise projected
observation and upper-amplitude scope stated there.

The auditor co-derived ISR's same-band estimate, which is a disclosed
dependency of ASR2. The independent reconstruction below concerns the
three-variable balance, localized risk calculus and new ASR6--7 theorem.

## Local risk and exact faces

For `p_a=P_a p_0`, `q_a=P_a q_0` and `b=q_a/p_a`, direct differentiation
and symmetry of the constant stable generator give

`partial_a integral chi q_a^2/p_a
 = integral p_a b^2 L chi
   - integral p_a(y) integral chi(y+u)(b(y+u)-b(y))^2 nu(du)dy`.

Subtracting this from the derivative of the binary second-moment mass
gives ASR3.3 with the displayed receiving-point cutoff, a nonnegative
`D_chi`, and `|B_chi|<=C Q^(-sigma)`. The cutoff is not silently removed
from the fractional energy. Positive noise amplitude justifies the
calculus before any lower-amplitude limit. Thus the linearly tilted
localized risk is monotone; ordinary localized risk need not be.

The localized hidden-row response bound is valid for the *risk*
perspective as used in ASR3, not just for information. After subtracting
the fine squared error, the weighted squared factor is
`4 r_chi-3 e_chi`, by conditioning on the fine observation and the
independent second noise. The cutoff difference must be integrated
against the signed noise score first. This produces `L_j P_(a/2)chi`
and hence the stated `C h^sigma Q^(-sigma)` error. No unweighted risk
is substituted in this step.

For `F=integral_L^U r da`, the exact Leibniz calculation is

`D0 F = A h^sigma(r_U-r_L)-J-U' r_U+L' r_L
      = -J-(U'-A h^sigma)r_U`,

because `L'=A h^sigma`. Dividing by `W=U-L` gives ASR4.2 exactly.
In particular there is neither an unpaid `A r_U` term nor a nonzero
lower-face flux. Applying monotonicity to `r+C a Q^(-sigma)` on the
subinterval `[L,U/2]`, whose relative length is at least `1/3`, proves
ASR4.3 after using the localized half-band identity. Its only error
after multiplication by `W'/W` is `C h^(sigma-1)Q^(-sigma)`, integrable
for every positive sigma.

## The paid logarithmic budget

The two Cauchy--Schwarz factors in ASR5 are respectively bounded by
`C_Q log(U/L) S^(-beta)` and
`C_Q S^(-beta)+C T U Q^(-sigma)`. Since `h^sigma/W` is uniformly
bounded, the normalized response has exactly the three terms shown
in ASR5.2. The statement remains correct with the absolute response
inside the amplitude integral, which is the stronger form used to
bound the signed integral.

For `w=S^eta`, `D0 w=eta S^(eta-1)/h`. Therefore the integration by
parts sign in ASR6.1 is negative. In the resulting upper bound for
the positive debit, the terminal-time and lower-horizon faces are
favorable; the actual initial-time and upper-horizon faces are retained
and bounded as stated. The weight derivative costs exactly

`C_Q integral_(S_H)^infinity S^(eta-1-beta)dS`,

which is finite precisely for the advertised `eta<beta`. The response
is integrated in `dh`, not `dh/h`, after normalization. Its estimate
and the cutoff error then yield ASR6.3. This is a genuine uniform tail
budget in the allowed sharp window and does not use any false
monotonicity in the changing shear `X+hV`.

For ASR7 restart the constant-noise chain at `U/2` with bounded new
color `A0=E[I|X+hV+N_(U/2)]`. Its final posterior is still the original
`b_U`, and its localized residual squared error is exactly
`e_chi(U)`. Its next half-band debit is at most that residual by the
same weighted orthogonality. ISR6 bounds the constant-generator
information response by `C e_chi(U)/U+C Q^(-sigma)`. The localized
information identity above then gives ASR7.1, including its
`integral p b^2 L chi` correction. Although `A0` is not binary, this
information calculation and the ISR bound require only a bounded
color; no binary-mass identity is incorrectly applied to `A0`.
Multiplication by `U/h` yields exactly the claimed projected vertical
energy budget with the same integrable cutoff error.

## Unpaid transfers

The actual estimate concerns `X+hV+N_(B h^sigma)`. It does not concern
the characteristic amplitude `A h^(sigma+1)/(sigma+1)`, nor the
full-phase posterior. The lower-amplitude surface has zero characteristic
flux, and varying h to identify two noise amplitudes also changes the
hidden shear. ASR8 states these issues accurately. No contraction for
arbitrary row contrast follows from the narrow-band Young inequality.
The unrestricted target therefore remains open despite the valid new
upper-band theorem.
