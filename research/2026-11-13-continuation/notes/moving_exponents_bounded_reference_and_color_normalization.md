# Moving exponents with the exact bounded reference: log terms and color normalization

Date: 2026-11-13. Author: /root/current_bound.
Abbreviation: MEP.
Status: exact parameter-derivative and normalization calculations;
independent audit requested. The native current bound remains open.

This tests gamma(z)=1+epsilon/(1+z) against the normalized-mark debit.
The exact mass-preserving reference cancels bare log densities and gives
a uniform bound on the remaining log-ratio terms. That favorable algebra
does not preserve NPD's small physical-current factor after a color
entropy is normalized to have a fixed positive coarse face.

## MEP1. Keep the native law and reference fixed

Use BRCI/LFB's SAME fixed-h0 actual population, live field, original birth
coordinate, true exit convention and TBC observation. At a positive copy
floor let P0,P1 be its actual colored output densities, P=P0+P1, and

    Q=cP+(1-c)K*P,       0<c<=1,                         (MEP1)

where K is the SAME fixed positive mass-preserving reference convolution
as in BRCI/HSR. Thus Q>=cP and

    int P=int Q=M.                                     (MEP2)

All integrals retain the birth coordinate and any finite horizon
integration already selected. Convolution acts only in the actual
output variable. No density of the unsmoothed physical law is assumed.

For an additional bounded latent label A carried by that same population,
write C=E[A k_tau(output-X-tau V)] and a=C/P, so |a|<=A_*.
An original bounded row value q(t,X,V,w) may be used as A at a fixed mark.
This does not identify that bounded original label with the non-even
natural physical row; any use of the latter keeps its true drift/tails.

In parameter differentiation below P,C,Q are held fixed. Their actual
time/copy derivatives remain separate terms. In particular no derivative
of a measurable row label is inferred from the formulas.

## MEP2. A relative coefficient potential has no bare log-density cost

For gamma=1+delta with 0<=delta<=delta_*<1, define

    Phi_gamma(P,C,Q)
       =C^2 P^(gamma-2) Q^(1-gamma)
       =P a^2 (P/Q)^delta.                            (MEP3)

This is jointly convex for 1<=gamma<=2. Indeed it is the perspective
in Q of (x,y)->y^2 x^(gamma-2); the two-variable Hessian determinant
is 2(2-gamma)(gamma-1)y^2 x^(2gamma-6)>=0, and the remaining diagonal
conditions are nonnegative. Vector/Hilbert numerators use the same
quadratic-form proof or finite-dimensional projection.

Common convolution of ALL THREE coordinates therefore has the usual
convex-information sign. The reference relation MEP1 commutes with a
common convolution because K is fixed. This is an auxiliary observation
statement, not a physical-time row derivative.

The exact exponent derivative is

    partial_gamma Phi_gamma
        =Phi_gamma [log P-log Q]
        =Phi_gamma log(P/Q).                         (MEP4)

There is no log C term and no uncanceled bare log P term.
Set r=Q/P>=c. For r>=1,

    P a^2 r^(-delta) log r
        <=A_*^2 P log r<=A_*^2 Q.

For c<=r<=1,

    P a^2 r^(-delta)|log r|
        <=A_*^2 c^(-delta_*)log(1/c) P.

Consequently

    int |partial_gamma Phi_gamma|
       <=A_*^2[ int Q+c^(-delta_*)log(1/c)int P ]
       <=C(c,delta_*,A_*) M,                         (MEP5)

uniformly as gamma decreases to one. Also

    0<=int Phi_gamma<=A_*^2 c^(-delta_*)M.            (MEP6)

These estimates apply after averaging any family of bounded labels
against a probability mark measure. They do not authorize integration
against the infinite unnormalized Levy measure.

For gamma(z)=1+epsilon/(1+z), z>=z0, the COMPLETE explicit exponent
term is gamma'(z) partial_gamma Phi. Its variation is bounded by

    C M epsilon dz/(1+z)^2.                          (MEP7)

If a comparison has amplification
G(z)=[(1+z)/(1+z0)]^kappa, 0<=kappa<1, then

    int_(z0)^infinity G(z)
           int |gamma'(z)partial_gamma Phi| dz
       <= C M epsilon/[(1-kappa)(1+z0)].             (MEP8)

This is the precise weighted endpoint payment suggested by a hypothetical
normalized-mark clock C(gamma-1)(2-sigma)dz, whose exponent would be
kappa=C epsilon(2-sigma). The parameter calculation is valid without
a generic occupation estimate. The current inequality producing that
clock for this different potential is NOT proved here.

## MEP3. Why the bounded relative density power cannot prove occupation

For the main relative density power
E_gamma=int P^gamma Q^(1-gamma), MEP1--2 give

    M<=E_gamma<=c^(-delta)M.                          (MEP9)

The lower bound is Jensen for r^(-delta) under P/M, since its mean
r is int Q/M=1. The upper bound is pointwise.

Thus E_gamma is automatically bounded for EVERY observed probability
with this self-containing reference. At gamma=1 it is just mass.
A uniform estimate of E_gamma gives no absolute L^gamma density
bound, uniform integrability of the physical density, or spatial
communication. CSI already excludes a generic full-phase occupation
conclusion for the unrestricted class.

The same warning applies if Phi_gamma is used as an auxiliary label
potential: its boundedness is useful for that auxiliary budget, but
is not a fine color trace.

## MEP4. The exact normalized color entropy and all exponent terms

Let u=P1/P and define, for 0<delta<1,

    h_delta(u)
       =[1-u^(1+delta)-(1-u)^(1+delta)]/delta,
    N_delta(P0,P1,Q)=P r^(-delta)h_delta(u),          (MEP10)
    C_delta=delta N_delta
       =[P^(1+delta)-P0^(1+delta)-P1^(1+delta)]Q^(-delta).

The same fixed color regularization as BRP may be applied first
by replacing P_i with P_i,eta; it leaves P and Q unchanged.
Use 0 log 0=0 at zero colors.

The following integral formula makes the limit and derivative precise:

    h_delta(u)
      =u int_0^(-log u)exp(-delta s)ds
        +(1-u)int_0^(-log(1-u))exp(-delta s)ds.

Hence

    h_delta -> h_Sh(u)
         :=-u log u-(1-u)log(1-u),                   (MEP11)
    partial_delta h_delta
      =-u int_0^(-log u)s exp(-delta s)ds
       -(1-u)int_0^(-log(1-u))s exp(-delta s)ds<=0,  (MEP12)
    |partial_delta h_delta|
       <=(1/2)[u log^2 u+(1-u)log^2(1-u)]<=C.        (MEP13)

In particular this convergence is uniform in u. Moreover

    2u(1-u)<=h_delta(u)<=h_Sh(u)<=log2.              (MEP14)

The lower bound follows because h_delta decreases in delta and
h_1=2u(1-u).

The full parameter derivative of the NORMALIZED potential is

    partial_delta N_delta
       =P r^(-delta)
            [partial_delta h_delta-h_delta log r].  (MEP15)

In raw-density notation the same derivative is

    Q^(-delta)/delta {
       P^(1+delta)log(P/Q)
        -P0^(1+delta)log(P0/Q)
        -P1^(1+delta)log(P1/Q)}
                         -N_delta/delta.           (MEP16)

The last term is the derivative of normalization by delta and is
essential. MEP15 proves its cancellation with the apparent singular
terms in MEP16. Bare density logarithms again combine into log ratios
and color logarithms.

There is a useful one-sided sign. For r>=1 both terms in the brackets
of MEP15 are nonpositive. For c<=r<1, MEP12 gives

    (partial_delta N_delta)_+
                    <=log(1/c) N_delta.             (MEP17)

Thus along the native direction tau increasing, where
delta(tau)=epsilon/[1+log(1/tau)] has positive derivative,
the adverse explicit exponent work is at most

    delta'(tau)log(1/c) int N_delta.

Its total clock is at most log(1/c) times the total increase of
delta, hence O(epsilon) on a fixed fine interval. When Q=P, it is
nonpositive exactly. An absolute estimate also follows from MEP5,
MEP13 and MEP14, with total mass replacing density norms.

These are parameter facts only. N_delta is not jointly concave in
(P0,P1,Q): its second derivative in Q is positive when both colors
are nonzero. The raw BRCI source/common-defect sign therefore cannot
be assigned to N_delta merely from its concavity in u.

## MEP5. Exact coarse scale and cancellation of the proposed small gain

Put B=int P u(1-u). If B>0, Jensen under the probability
P u(1-u)/B and int Q u(1-u)<=M/4 give

    int N_delta
       >=2B (4B/M)^delta,
    int N_delta<=c^(-delta_*)M log2.                 (MEP18)

Thus a fixed positive native coarse Brier floor yields a fixed positive
coarse floor for N_delta, uniformly for 0<=delta<=delta_*.
For its unnormalized version C_delta, the coarse floor and ceiling
are BOTH proportional to delta.

At every fixed delta all raw gradients, generator pairings, source
pairings and supporting-plane differences scale linearly:

    physical current of C_delta
             =delta times physical current of N_delta.  (MEP19)

For example, before color regularization,

    partial_(P_i) N_delta
       =(1+delta)/delta r^(-delta)[1-u_i^delta],
    partial_Q N_delta=-delta N_delta/Q,

where u_0=1-u and u_1=u. As delta decreases to zero these converge to

    -log u_i,                 0,                    (MEP20)

respectively. Hence the normalized physical current approaches the
binary Shannon current, rather than zero. With a fixed positive color
regularizer, the exact BRCI composite derivatives and its actual
reference derivative have the same limit; the Q term tends to zero.
Positive-floor kernel scores justify the paired full-mark limit
without differentiating the physical coefficient.

Accordingly, a proposed bound of the schematic form

    current(C_delta)<=C delta D_coefficient+...

becomes

    current(N_delta)<=C D_coefficient+...

after the normalization required by MEP18. The small delta factor has
canceled. In particular a normalized-mark debit of size
C delta(2-sigma)dz in the unnormalized equation becomes
C(2-sigma)dz in the normalized one. Setting delta=epsilon/(1+z)
does not restore a small logarithmic clock after this cancellation.

The derivative of C_delta=delta N_delta does not evade this:
dC_delta=delta dN_delta+delta' N_delta d tau. Dividing by delta
requires subtracting delta' N_delta/delta when solving for dN_delta.
MEP15--16 are the full resulting exponent work. Keeping the leading
delta' N_delta term as an extra favorable correction would be an
incorrect normalization.

No inequality transferring NPD to either color current is asserted.
MEP19 identifies the factor any such transfer must preserve.

## MEP6. An admissible moving BRP family has a nondegenerate Brier limit

A different test stays inside BRP's genuinely jointly concave framework.
Let 0<delta<=1/2, set

    p=1-delta,       a_reference=1,
    gamma_reference=(c/2)delta,
    f_delta(r)=1+(c/2)delta(1-r^(-1)),
    Psi_delta=P U_eta^(1-delta) f_delta(r),          (MEP21)

where U_eta=u_eta(1-u_eta) uses the SAME fixed color regularizer
on each differentiated characteristic.

BRP3 holds with a uniform strict margin: its upper threshold is
2c delta/[1+delta(1-2c)], whereas the choice is c delta/2.
Also

    3/4<=f_delta(r)<=5/4,       r>=c.

Thus the potential remains degree-one and jointly concave on the
same reference cone. Its explicit parameter derivative is exactly

    partial_delta Psi_delta
      =P U_eta^(1-delta)
          [-f_delta(r)log U_eta+(c/2)(1-r^(-1))].     (MEP22)

It is nonnegative: -log U_eta>=log4, f>=3/4, and the second
summand is at least -1/2. It is bounded above by C P uniformly in
eta, delta and r, since x^p |log x|<=1/(e p) for p>=1/2.
Hence along the native tau direction the explicit parameter work
is adverse, but its amplified total is bounded by the same
O(epsilon/[(1-kappa)(1+z0)]) expression as MEP8.

This family also has the useful fine estimate

    int Psi_delta<=C[B+eta M+delta M],               (MEP23)

because x^(1-delta)-x<=C delta on 0<=x<=1/4 and
|f_delta-1|<=C delta. Its coarse floor is uniformly comparable to
the original positive Brier floor.

However, at delta=0 the functional becomes

    P U_eta=(1-eta)^2 P u(1-u)+eta(2-eta)P/4.

The mass term has zero homogeneous current, so the native
retained-half homogeneous current converges, at a fixed positive
floor and fixed eta, to

    (1-eta)^2 H_B.                                   (MEP24)

This follows directly from BRP's raw derivatives and BRCI's exact
sender/reference formula. The reference derivative vanishes with
gamma_reference, and paired small marks/full tails have the same
TBC domination. Letting eta then decrease gives the original H_B.

Thus MEP21 retains a nondegenerate coarse face precisely while
retaining an order-one native Brier current. NPD's gamma-1 gain is
not a consequence of choosing p=2-gamma in this family. Obtaining
that gain would require a new signed native current theorem, not
just the admissible parameter derivative in MEP22.

## MEP7. Outcome of this test

The exponent-derivative obstacle itself is payable with the exact
mass-preserving bounded reference. MEP4--8 account for every log
density in the coefficient potential; MEP15--17 account for both
color logarithms and the normalization term. A moving BRP family
also has a uniformly bounded explicit parameter term.

The proposed closing gain does not follow. Absolute relative power
is automatically bounded and carries no occupation information.
An unnormalized color deficit has a delta-sized coarse face;
normalization cancels the same delta in its physical current.
The concave BRP alternative has a fixed Brier face and correspondingly
has no proved vanishing current factor.

The next mathematical action is a genuine native signed-current
estimate for an explicitly selected nondegenerate color functional,
with its actual reference and retained common square. The present
parameter computation supplies one auxiliary endpoint payment if
such an estimate is found; it is not that estimate.

Frozen sources checked:

- NPD, same-window notes/nonlocal_power_current_and_markwise_convex_defect.md,
  cbd662110034bd91d4b046d6038b16ba055731ea.
- NMV, same-window notes/normalized_mark_variation_and_endpoint_power_loss.md,
  09c6659a22f59bfaf88c10f4c50cfc36f7cff251.
- BRP, research/2026-11-10-transport/notes/bounded_one_sided_reference_power_potential_and_source_payment.md,
  eac97c5503aef4ae3a4c8e34e9c179c865c9896e.
- BRCI, research/2026-11-10-transport/notes/bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a.
- LFB, research/2026-11-10-transport/notes/integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe.
- TBC, research/2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- PCH, research/2026-10-30-second-window/age_power_coefficient_heat_potentials.md,
  6c2655ba1fcf8a13ef59bfcd09a990a66c2e76c0.
- CSI, research/2026-11-03-window/alternative_common_start_phase_density_obstruction.md,
  bea4f5ad4d49885a09fdae9fb51b3c94de65084d.
