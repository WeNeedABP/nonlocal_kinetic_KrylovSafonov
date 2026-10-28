# Augmented scalar controls: viscosity growth and a fixed-exponent row theorem

Date: 2026-10-28. Author: `/root/reset_trace`. Status: complete auxiliary
variant and alternative proper-class proof; fresh delta audit requested.
This is independent of the OCM/LSP actual-law composition proving RWL.
It does not resolve the unrestricted target.

The one-sided residual route is UAT,
`reset_trace_nonproduct_ui_residual_transfer.md`, frozen
`9ea06b7ab3d690239d19ac7988881fb02d09a5ce`, with independent audit
`counterexample_probe_nonproduct_ui_transfer_audit.md`, frozen
`638cc6f94492a1e939b97010f50cd9747c92d207`.
The only change needed for its entropy payment is the explicit rank-two
cutoff representation below. Its nonnegative exterior-payoff scope is
retained exactly.

## ASV1. A fixed compact convex class of scalar-reference rows

Let dmu_log=|w|^(-d)dw and dmu_2=(1 wedge |w|^2)nu_sigma(dw).
Define the augmented GLOBAL class

    C_B={ (A,k): A in [lambda,Lambda],
                k(w)=k(-w), lambda<=k(w)<=Lambda,
                int |k(w)-A|^2 dmu_log<=B }.           (ASV1.1)

The scalar A is a control and can vary with the phase base when a
coefficient is selected. The admissible set itself is fixed and independent
of time and phase. It is compact and convex in
`[lambda,Lambda] times L-infinity(mu_2) weak-star`. Indeed the ellipticity
and evenness constraints are closed, and on each compact increment
annulus joint convergence of A and k gives weak L2 convergence of k-A.
Lower semicontinuity followed by annulus exhaustion preserves the global
budget. Convexity follows from convexity of the squared norm in the pair.
The compact set is metrizable because L1(mu_2) is separable.

Define M_B^- and M_B^+ by infimum and supremum of L_k over these pairs.
They are translation invariant in the kinetic base and invariant under
the reflection used in SNR. They also scale into the SAME class: k(w)
becomes k(rw), A is unchanged, and dmu_log is dilation invariant.

The full-time inf-envelope, a.e. Alexandrov interpretation, fixed-k
reverse-Fatou residual proof, and countable dense near-minimizer selection
in UAT2--3 therefore apply unchanged. In particular a selected pair
(A_delta(z),k_delta(z,w)) is jointly Borel, and every selected row obeys
(ASV1.1). For a viscosity supersolution Tg-M_B^-g>=-H the smooth
nonnegative envelope approximation has

    T U_delta-L_(k_delta)U_delta>=-H-R_delta-eta,
    0<=R_delta<=C_epsilon,
    ||R_delta||_(L1(K))->0                              (ASV1.2)

at each fixed envelope parameter epsilon. No product Jensen identity
or uniform supremum-norm convergence of R_delta is asserted.

## ASV2. The literal cutoff loses the row class but keeps uniform EDH

A state-dependent small-jump scalar process is unnecessary. For r>0 use

    k_(delta,r)(z,w)=lambda 1_(|w|<r)
                           +k_delta(z,w)1_(|w|>=r).   (ASV2.1)

This has a literal additive lambda-small-jump plus finite-proposal
construction, with Markov restart and the original stable bounds.
It need NOT belong to C_B: its behavior below r can differ from the
selected scalar A_delta on an infinite logarithmic interval.

Instead write its EXACT EDH decomposition as

    k_(delta,r)
       = A_delta(z)1_(|w|>=r)+lambda 1_(|w|<r)
                          +(k_delta(z,w)-A_delta(z))1_(|w|>=r).

The first line is the rank-two Hilbert factor

    b(z)=(A_delta(z),lambda),
    c(w)=(1_(|w|>=r),1_(|w|<r)).                       (ASV2.2)

Here ||b||<=sqrt(Lambda^2+lambda^2) and ||c||=1. The remainder has
global logarithmic square budget at most B by truncation. Thus EAD
gives a uniform actual phase-occupation entropy constant independent
of r, delta, the selected scalar field, and the near-minimizer accuracy.
The same bounds hold under every kinetic rescaling and restart used by
the normalized growth argument.

The cutoff error on the fixed smooth receiving-nonnegative comparison
test is still C Lambda ||D_v^2G_delta|| r^(2-sigma). All other UAT4--5
steps are unchanged. In particular under the SAME actual cutoff law,

    E int_0^tau R_delta
       <=M_0 ||R_delta||_(L1(K))+C_epsilon C_E/log M_0.

Choose M_0, then delta, then r and eta, at the fixed envelope parameter.
Only compact interior positive stopping payoffs pass to the original
function; arbitrary exterior nonnegative exit payoffs are discarded.
The HHC finite-chain comparisons and deterministic growth recurrence
therefore pass with structural constants. The cutoff's failure to remain
in C_B causes no gap: the argument uses its explicitly verified stable
characteristics, entropy bound and Markov restart, all of which hold.

## ASV3. Uniform viscosity reference estimate and Liouville

Consequently bounded continuous patched-viscosity sandwiches

    M_B^-u-H<=Tu<=M_B^+u+H                             (ASV3.1)

have a uniform interior Holder estimate, by the same two-sign growth
and nested-box argument as UAT5/HHC5. The constants depend only on
d,sigma,lambda,Lambda,B. The opposite sign uses
M_B^-(-u)=-M_B^+u. The reference class is exactly scale invariant.

Let gamma>0 be a Euclidean exponent from that estimate. An ancient
continuous homogeneous sandwich in this class with growth R^alpha,
0<alpha<min(gamma,sigma,1), is constant in phase. The proof is the
audited fixed-order clipping argument: at radius R the altered tail
costs C R^(alpha-sigma), the scaled norm and source are O(R^alpha),
and the equal-time separation gains R^-gamma. Continuity supplies the
terminal cap. No comparison at discontinuous exterior traces is used
in this Liouville application, where the whole profile is continuous.

## ASV4. Increasing sliding windows converge to the global control class

For L>0 define the fixed augmented sliding class

    C_(L,B)={ (A,k): A in [lambda,Lambda], k even in [lambda,Lambda],
       sup_(r>0) int_(r<|w|<exp(L)r)|k(w)-A|^2 dmu_log<=B }.
                                                               (ASV4.1)

This is also compact and convex in the same topology. Each finite
window is a compact-annulus L2 constraint; rational radii suffice by
continuity of the window integral in its log center. The classes are
nested as L increases, since a shorter window is contained in a longer
one, and

    intersection_(L>0) C_(L,B)=C_B.                    (ASV4.2)

For the nontrivial inclusion, any fixed compact annulus lies in a long
enough window. Its squared integral is at most B; monotone exhaustion
gives the global budget. The reverse inclusion is immediate. Kinetic
increment dilation preserves every C_(L,B), with scalar A unchanged.

This also proves the operator stability needed in a failure blowup.
Take L_n increasing to infinity and a sequence of patched smooth/local
uniform test profiles with uniformly controlled small-increment Hessians
and alpha-growth tails, alpha<sigma. Near-maximizing or near-minimizing
control pairs in C_(L_n,B) have a joint convergent subsequence. Every
fixed compact-annulus budget eventually holds, so its limit lies in C_B.
On a middle annulus the second differences converge uniformly and the
coefficient pairings pass weak-star; small and large increments are
uniformly paid by the Hessian and growth bounds. Hence the limiting
extremal value is bounded by the appropriate C_B extremum. The reverse
bound follows by using each fixed control pair in C_B, which belongs
to every C_(L_n,B). Thus both extrema converge in the required patched-
test passage. No common scalar reference field over base points is
selected or passed pointwise.

## ASV5. Independent fixed-alpha proof of the row-wise sliding theorem

Consider the exact RWL hypothesis: at each admissible base z there is
a measurable scalar a(z) in [lambda,Lambda] such that the original
kernel row belongs to C_(L,B). Thus the classical equation is sandwiched
between the FIXED extremals for C_(L,B), although its selected scalar
and row may depend arbitrarily on t,x,v.

Fix alpha<min(gamma,sigma,1), where gamma is the reference exponent from
ASV3. If no finite window length has a uniform weighted same-time alpha
estimate, choose L_n increasing to infinity and normalized original
classical inputs with diverging seminorm. Apply the unchanged fixed-alpha
STF blowup. Every normalization preserves C_(L_n,B). Its compactness,
original far-tail control and near-maximizing pair yield an ancient
continuous profile of alpha growth with two distinct normalized values
at the same terminal time.

Apply ASV4 at each patched contact to pass the restricted extrema.
For essential sources, first truncate the ORIGINAL classical extremal
at a large receiving radius inside the classical region. At a fixed
smooth input its truncated control family has a common phase/time
continuity modulus, uniform in all admissible controls, by the uniform
kernel bounds. Its infimum and supremum are therefore continuous as
well. The a.e. inequality extends to each base with the paid large-tail
debit before any touching test is inserted. Then the usual small/middle/
large increment passage gives the homogeneous C_B sandwich. No original
measurable source representative is evaluated at a contact.

ASV3 forces this limit to be constant in phase, contradicting its same-
time normalization. Hence some finite L_* has a uniform fixed-alpha
same-time estimate; STF2 gives a positive Euclidean Holder estimate with
constants depending only on d,sigma,lambda,Lambda,B. This is the RWL
proper-class conclusion by an independent fixed-exponent PDE route.

The proof uses neither alpha->0 nor a sharp-profile martingale
realization, conserved-label extraction or limiting-law communication.
It does use the fully audited EAD/HHC entropy-growth input through UAT.
Arbitrary rows with full rough activity on every logarithmic scale need
not satisfy the sufficiently long-window premise. The unrestricted
research target remains open.
