# Independent audit of the exact-martingale replacement calibration

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Verdict: **NO_GAP_FOUND** for the explicitly stated additive Fejer family.

Frozen source: `label_rigidity_replacement_martingale_calibration.md`,
blob `a45e539f56117edc42c917e37126d0601de3cbdc`.
Read alongside the complete LRO source at
`7ff2d4eb1b2a0905716bd54c8a040c8f9ecd7deb` and its bounded-jump and
adaptive-scalar corollaries. The independent LRO audit is separate;
this note audits the exact-martingale modification and its consequence.

The inherited setting is one velocity dimension and 1<sigma<2. The
order restriction is now explicitly stated in the source, as requested
during this audit. Its final Fourier summability uses sigma>1.

For the ONE additive law with deterministic actual symbol psi(n),
future velocity increments are independent of the full natural past.
Thus

    U(t,V_t)=alpha[C+P_(T-t)g_N(V_t)]
            =E[alpha(C+g_N(V_T))|F_t]

is a true bounded martingale. Positivity and contraction of the Markov
semigroup preserve the stated range O(alpha). The jump quadratic
variation has expectation
E U(T,V_T)^2-E U(0,V_0)^2<=C alpha^2. The field has no continuous
martingale part, so this is exactly the full actual jump-energy budget.
For small alpha its values already lie in [0,1], hence clipping has no
effect or source. Translation-semigroup contraction preserves the uniform
C^beta seminorm of g_N for every fixed beta<sigma-1.

Let c_t be any predictable scalar in the fixed bounded allowed interval.
For each CURRENT value of c_t, Fourier expansion and the triangle
inequality give, pointwise in v,

    |(c_t L_1-L_k)P_s g_N(v)|
      <=C sum_(n!=0) |n|^sigma |g_hat_N(n)| exp(-s psi(n)).

This differentiates neither c_t nor its state/history dependence.
The constant is uniform in that current scalar value. With s=T-t,
Tonelli and psi(n)>=c|n|^sigma imply

    int_0^T |n|^sigma exp(-s psi(n))ds<=C.

LRO's coefficients satisfy |g_hat_N(n)|<=C|n|^(-sigma), uniformly
in N. The absolutely summable upper bound therefore proves

    E int_0^T |(c_t L_1-L_k)U(t,V_t)|dt<=C alpha

uniformly in N and all permitted adaptive scalars. The bound holds
before taking the actual-law expectation, so Haar stationarity is not
needed for this conclusion.

For the bounded-jump version the actual symbol satisfies
psi_R(n)>=c_R|n|^sigma at all nonzero integer frequencies: tail removal
changes the full symbol by O_R(1), and finitely many remaining positive
frequencies have a positive minimum ratio. The scalar truncated symbol
is at most C|n|^sigma. The same pointwise and time-integrated argument
therefore applies to g_(N,R), with constants allowed to depend on R.

The scope distinction is material. The stationary LRO field has a
nonzero actual finite-variation source continually restoring high
frequencies. The exact martingale modification damps each frequency over
its actual lifetime; time integration supplies the inverse-symbol factor
which removes this particular divergence. This proves neither a general
variable-coefficient replacement estimate nor a uniform bound for all
bounded martingale terminal data. The Fourier/Wiener summability of this
explicit family is being used. The source correctly retains those
limitations and does not claim that LRO contradicts the full sharp
two-anchor/profile construction.
