# The actual resolution bound with a full selected physical clock retained

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: conditional-clock extension of the audited ASR estimate;
independent audit requested. It retains RSG's exact fresh selected
clock and bounded-moment reduction, not a full complementary non-A
clock of a different construction.

## CSR1. Subtract the known selected path before applying a kinetic formula

Retain the SAME actual law and finite A source as ASR. Let C be the
complete marked fresh selected B Poisson measure on [0,T], including
physical marks w and any q labels. Its deterministic even marginal
j(w)dw has finite second moment in the inherited bounded-q reduction.
By RSG3, conditional on almost every C, the remaining jump measure
has its genuine predictable compensator K_u(w)-j(w), with its actual
history dependence, evenness and stable upper bound preserved.

For sigma>=1 do not sum the selected small marks absolutely. Let
S_B be their symmetric-truncation compensated Levy integral. It has
a cadlag version measurable from C. RSG8 proves that under the
conditional law the transformed coordinates

    Vtilde_u=V_u-S_B(u),
    Xtilde_u=X_u-int_0^u S_B(a)da

satisfy Xtilde'=Vtilde and the remaining semimartingale characteristics.
The original V itself need not be a semimartingale after revealing
its infinite-variation selected path. The transformed remaining
velocity has the same uniform second-moment rate bound and bounded
initial moment needed for ASR's fixed-observation identity.

The A channel is among those remaining jumps. Its finite compensator
and whole-count construction are preserved by RSG; every accepted
receiving shift is still the same physical velocity increment w with
|w|<=R0. The accepted carrier and its path dependence may transform,
but ASR uses only this shift bound and the incoming rate bound. No
new source or continuation law is introduced.

## CSR2. The bound is uniform over the retained clock

Conditionally on C form the whole/recent physical measures mu^C,n_h^C
with the original weights G_u,Z_h(u). Let L_C be their actual
conditional accepted-source mass. The pointwise bounds

    h n_h^C<=mu^C,  int_0^T mass(n_h^C)du<=L_C,
    S_tr,obs^C<=kappa_R m^C

hold with the same kappa_R as ASR. The old whole population remains
between one and two times its conditional unweighted law.

Translation by the known pair
(int_0^u S_B(a)da,S_B(u)) changes neither the entropy under the
translation-invariant full-phase Student kernel nor its covariance
derivatives. The known added velocity is a common advection and
cancels in J_n-r J_m. Thus the physical relative current equals the
current of the transformed remainder law in translated coordinates.
There is no unpaid current from the known, possibly infinite-variation
selected path.

Apply ASR to that conditional transformed law. Its constants depend
only on the inherited upper bounds, source rate and observation
parameters, not on C. In particular the source Jensen step is linear
in L_C and introduces no inverse small-source normalization. For
almost every clock,

    int_0^T H_psi(m_(S,R)^C,n_(S,R)^C)du
       <=L_C log(1+kappa_R)
          +C_d L_C[1+log_+(hR/S)]
          +C h L_C R^(-sigma).                    (CSR1)

If L_C=0, the recent population is zero and CSR1 is immediate.
Averaging over C gives exactly ASR8 with L=E L_C, now for the MORE
informative full-clock-labeled entropy. Coarsening physical marks
to a time/q clock, or discarding any portion of its labels before
taking entropy, only decreases the convex perspective, so the same
upper bound holds for those versions as well.

An additional common Gaussian observation whose covariance is a
measurable function of the retained clock also decreases entropy on
each fiber. CSR1 therefore survives that observation without needing
a current comparison for it. This last statement is an entropy VALUE
comparison, not a nonlinear current-mixture identity.

## CSR3. A bounded future Doob addition has a cap-free value cost

For any positive pair (m0,n0) and positive b<=K m0, Taylor's formula,
psi'(r)=log(1+r)<=r and psi''<=1 give

    H_psi(m0,n0+b)
       <=H_psi(m0,n0)+K mass(n0)+(K^2/2)mass(m0).    (CSR2)

The perspective decreases as its old denominator increases, because
its old derivative is log(1+r)-r<=0, and increases as its numerator
increases. For the actual terminal-Doob priors at t=s+ell,

    m_D>=m_0,
    n_D=exp(-ell/h)n_0+b,  0<=b<=K_ell m_0,
    K_ell<=C min(ell/h,1),

so, after ANY same common observation,

    H_psi(m_D,n_D)
       <=H_psi(m_0,n_0)+K_ell mass(n_0)
                                   +(K_ell^2/2)mass(m_0).    (CSR3)

This holds on the actual full selected-clock fibers, and may then
be coarsened or combined with an independent observation clock.
The time-integrated addition is at most K_ell L+C T K_ell^2.
Thus CSR1 supplies the corresponding coarse-resolution Doob entropy
budget as well, with no log(1/h) loss from that bounded future term.

Neither CSR1 nor CSR3 identifies a fine entropy limit at fixed h.
The unresolved logarithm log_+(hR/S) remains. No current convergence,
new strict entropy fraction, or replacement of the actual RSG clock
by a complementary label is claimed.
