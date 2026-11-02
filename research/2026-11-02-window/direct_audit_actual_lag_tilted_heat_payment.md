# Independent audit of the actual lag tilted-heat payment

Date: 2026-11-02. Reviewer: `/root/direct_contact`.
Candidate: `current_actual_lag_tilted_heat_payment.md`, frozen Git blob
`6f56fb842676fa20e0e62bcf0258cc9509cdaca6` (TLH1--7).
Status: **NO_GAP_FOUND in the stated actual-cohort, upper-clock and
inherited physical-balance scope.** The fine current itself and the
terminal future remainder are not thereby paid.

The reviewer read the candidate in full, together with ASI, FAC, RHM
and the saved logarithmic lag-strip transfer LSC. The independent
reconstruction below concentrates on the new death ordering, binary
lag faces, and the signs when the physical current is isolated. It
retains the inherited PWT/RCC/actual-source balance as a named premise;
it does not independently reconstruct all those earlier stochastic
constructions in this audit.

## ATL1. The binary lag derivative has the stated sign and budget

For C0(n,b)=int[n log n+b log b-(n+b)log(n+b)], the actual lag transfer
n'=-D, b'=D contributes exactly

    integral D log(b/n).

The common terminal-added Gaussian contributes minus its nonnegative
binary heat loss. This gives TLH4 with its displayed sign. ASI1 gives
a uniform upper bound b/n<=C before and after the common observation.
Thus only the POSITIVE part of the transfer term is bounded by
C mass(D); no lower bound on its negative part is silently substituted.
FAC6 supplies the stated strictly positive lower ratio on the fixed
finite source-age horizon when a finite-clock differentiation needs it.

The binary entropy value lies between minus its mass entropy and zero.
With bounded N and B<=C/H this costs C(1+log H)/H uniformly under common
observation. Integrating the exact lag derivative across J retains the
two values C0(left)-C0(right), with the source sign as in TLH6. A bounded
nonnegative averaging weight costs at most its supremum C_w/ell because
the heat loss is nonnegative. There is no derivative of the O(1)
relative-entropy value defect in this step.

For clock exhaustion, fixed positive spatial and velocity observation
make convolution continuous in L1 as the increasing Gaussian covariance
converges under the finite first-q moment. The homogeneous binary
entropy has at most linear growth and is continuous under this L1
passage. Each fixed-mark heat loss converges, and its nonnegativity
permits Fatou. This uses no false monotonicity of a heat loss under an
additional common observation.

## ATL2. Death-kernel order is a genuine Laplace-transform inequality

Put L0=ell^(-1), U0=h^(-1). Up to the common positive factor H^(-1),

    -q'(u)=integral_1^L0 a exp(-a u)da,
    -p'(u)=integral_1^U0 a exp(-a l)exp(-a u)da.

Extending the second upper endpoint to infinity makes the desired
inequality stronger. The difference density is nonnegative on [1,L0]
and nonpositive above L0. Its total mass equals

    (L0^2-1)/2-exp(-l)(1+l)/l^2.

This is nonnegative under ell<=1/4 and l>=3ell/2: the first term is at
least 1/l^2, since

    (1/ell^2-1)/2-4/(9ell^2)=1/(18ell^2)-1/2>=0.

Multiplication by the decreasing weight exp(-a u), u>=0, preserves
nonnegativity for a density with this single positive-to-negative sign
change. Compare that weight on the two intervals with its value at L0.
This proves TLH10 for every u>=0, with no assertion of complete
monotonicity of q-p.

The actual source weights are positive, so the kernel inequality gives
D_q>=D_l before and after observation. Since q>=n and log(1+r) is
nonnegative and increasing,

    integral D_l log(1+n/m)-integral D_q log(1+q/m)<=0.

This reconstructs TLH11 pointwise in the underlying measures. It is
stronger than a comparison of their total death rates.

## ATL3. Isolating the physical current preserves both favorable signs

Write the exact physical balance schematically as

    F'=P+C_state+L_v-L_tilt+B-D+O,

where B is the receiving birth, D is the positive death integral, and
O is the old-source contribution with function log(1+r)-r.
For the difference between n and q=n+b, solving for P gives

    P_n-P_q=E'-(C_n-C_q)-(L_v,n-L_v,q)
             +(L_tilt,n-L_tilt,q)-(B_n-B_q)
             +(D_n-D_q)-(O_n-O_q).

The death difference is nonpositive by ATL2. Because log(1+r)-r is
decreasing, O_n-O_q is nonnegative, so its NEGATIVE is nonpositive.
The receiving birth difference is bounded above after changing its
sign by q(0) int S_tr log(1+q/m). The stated actual domination
S_tr,obs<=C_R m_obs bounds this by C_R q(0) mass(q), hence by
C_R/(H ell). This keeps the actual receiving source and does not
replace it by a terminal or projected source.

RHM7 controls the adverse tilted-loss difference by the binary loss
paid in ATL1. The exact SMH Fisher difference and bounded current
velocity scores give the O(B) vertical-loss correction under the fixed
finite first-q clock. The inherited predictable state term is O_R(mass
n) after the stated even second-mark and observation-moderation bounds.
These are precisely the premises retained in TLH5.

The derivative E' is in PHYSICAL time with fixed lag. Integrating it
retains E(T)-E(0), or the compact-test term -int chi' E. The O(1) bound
for E is therefore not divided by ell. This reconstructs TLH14.

## ATL4. The attenuation defect has the required concavity

For the inherited perspective psi, the attenuation scalar satisfies

    [psi(theta r)-theta psi(r)]''
       =-theta(1-theta)/[(1+theta r)(1+r)]<0.

Its homogeneous perspective is concave. Therefore its common heat
loss is nonpositive, including in the tilted direction. When its
physical current is isolated using the same balance, that tilted-loss
difference enters with a PLUS sign and is favorable.

The death difference is

    theta D_ell [log(1+theta r)-log(1+r)]<=0,

again entering with a PLUS sign. The old-source difference equals
log(1+theta r)-theta log(1+r)>=0, entering with a MINUS sign. The
remaining adverse receiving birth is at most

    theta |log theta| k_ell(0) mass(S_tr)<=C/(H ell).

The state, vertical clock, and physical-time endpoint costs have the
stated bounds. This proves the signed attenuation estimate TLH15 and,
combined with TLH14, the final signed comparison TLH16.

## ATL5. Scope retained by this audit

The bound is uniform in the positive fine spatial observation scale,
with fixed velocity observation, fixed master upper variance cutoff,
the actual original source history, the prescribed independent future
observation clock, and the two physical-time/lag endpoint conventions.
It concerns an averaged SIGNED difference involving the actual PAST
cohort n_l and an attenuated coarse physical cohort. It is neither a
bound for an individual current nor an identification of n_l with the
fine physical population. The positive future Doob remainder and its
source-history payments are still separate. No closure of the original
Holder target is inferred.
