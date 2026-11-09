# Independent audit: fast Student sources and the all-order full current

Date: 2026-11-09 UTC. Auditor: native_regularization.
Source: notes/fast_student_sources_unify_all_order_current_and_transport.md.
Audited blob: **655afc4010e7585428f10ff8f6827bedbb64d677** (FAS v2).
Verdict: **NO_GAP_FOUND in the stated scope**.

The reconstruction started from v1, blob
92d3152d36890ac3c53191a7f55d8e4be7f4b4da. The auditor independently
flagged its missing plus before the cap term in FAS20. A direct
byte-diff confirms that v2 changes only that missing leading plus.
The exact v1 is preserved in versions. All conclusions below refer
to corrected v2.

## 1. Dependency and independence scope

The auditor read the entire FAS source, the entire frozen GTF
a3bc2cce5aff504b131d53db6d4468c32f977156 and PSC
03efad28fe1f52d423ce4253a6cde9c6dc1738c4 sources, and QSR's exact
refit proof and copy constants. The GTR identity and complete cap
conventions were reconstructed during ASC.

The auditor authored ASC3507c1c689110942907dffb21754f356616a8fe1,
which supplies the all-order signed-kernel and entropy legality
input. This audit therefore does not constitute a second independent
audit of ASC itself; ASC has the separate root audit. FAS's source
choice, mixed-prior coefficient estimate, GTF extension, assembly,
and remaining characteristic issue are checked independently here.

## 2. Actual source and the all-order first-order motion estimate

For a compact incoming support, the faster receiver is genuinely
dominated by the unchanged lower stable row: the ratio
r_ell(v')|v'-v|^(d+sigma) is bounded uniformly in incoming v.
Scaling kappa down gives the exact marked source, without making a
symmetry assertion about the row remaining after that mark.

Both fixed Student exponents pay the stated 1+beta moment. Only the
receiving velocity at birth uses this moment. The actual postbirth
law needs only its sub-sigma beta moment.

FAS8 has the correct first-event killing term. The killed generator
is G-J, so applying it to kappa(v)K(x) gives precisely
-kappa(v)bar_kappa K(x), rather than an arbitrary survival factor.
The transport coefficient v kappa(v) is bounded on incoming
velocities. This verifies time regularity separately for each
original immutable tag.

The free-flight estimate FAS9 factorizes
|v||x|^beta using the exact product birth. Its velocity remainder
uses the finite 1+beta receiver moment. In the actual-minus-free-
flight comparison, transport cancels before expectation; small
marks use two kernel derivatives and the full large-mark integral
uses beta<sigma. This proves the O(age) estimate at every order,
including after the displayed output velocity derivatives and for
the signed ASC kernel. No actual first velocity moment is restored
through this argument.

## 3. Birth scores, actual cohorts, and the mixed-prior term

The two-Student formula H_tau has the exact determinant tau^-d.
Its lower power is tau^(k_b+k_H-d), with spatial tail power
k_b+k_H. Fixed relative Student derivatives give a pure velocity
score independent of tau and a spatial score costing tau^-1.
Convolution and restriction to fixed balls of positive source mass
preserve the claimed copied-birth lower bound.

For both exponential and gamma-two age populations, the normalized
conditional mean age is bounded by a constant times
min(h,t-a). Normalizing both colors by the same z_j preserves
their posteriors. This proves FAS15 including the initial support
edge.

On |o|<=R, with epsilon R^(m_b) sufficiently small, the quotient
comparison bounds the velocity Hessian by a fixed constant.
Marks of length at most R remain in the 2R ball; longer marks have
their full stable tail bounded by C R^-sigma. On the output
complement the generic genuine-copy curvature C/tau is used, with
the actual beta moment. Choosing R proportional to
epsilon^(-1/m_b) yields the stated positive exponent
gamma_C=beta/m_b and the polynomial tau loss. The entire physical
postbirth time tail contributes O(h/tau), absorbed by the same
bound for h,tau<=1.

In FAS18 the coefficient covariance remains under Q and satisfies
|c_Q|<=C u_2(1-u_2). The increment belongs to u_1. This is legal:
u_1 has its own independently established curvature bound on the
good output ball, while Q u_2(1-u_2) integrates to Risk(Q).
The phase tail is controlled with Q's moment. There is no
identification of the two posteriors. The retained square has
coefficient bar_q_Q-A0>=lambda-A0>0 and hence the stated
nonpositive sign. This checks the consequential mixed-u step.

## 4. Transport refit extension and all support edges

GTF's age-ratio argument uses only the common polynomial copied
floor and upper bound. Before b its gamma/exponential density ratio
grows at most logarithmically in output phase. After b it subtracts
the nonnegative common scalar (t-b)P/h from Q; the remaining ratio
has the same logarithmic bound, and its refit numerator is unchanged.
Thus it does not use a false uniform postbirth bound on Q/P.

In the exact occupation equation, the -P_i/h terms cancel from the
posterior derivative. The remaining source numerator is paid by
the normalized O(min(h,t-a)) copied comparison divided by h.
ASC supplies the kinetic, rather than separately uncompensated
time and velocity, chain rule. This proves the uniform weighted
P|T0u| bound used by GTF.

The compact-output contribution to the refit is C_tau h R^(m_g);
its complement is C_tau R^(-beta/2). Their optimization gives
gamma_T=beta/(2m_g+beta). The postbirth contribution is O(h).
For the signed copy commutator the normalized differences are
O(h), the scalar initial deficiency integrates to O(h), and the
postbirth masses are also O(h). These facts reconstruct FAS19
without an actual first moment.

The generic lower exponent m_g=2(d+sigma) is legitimate even
with faster Students: it comes from the genuine additive copy
and survives convolution after restriction of the extra noise
to a fixed ball.

## 5. Complete inequality and its exact limitation

QSR's compact/tail refit interpolation yields
gamma_Q=beta/(m_g+beta), and the true cap term is ADDITIVE in
FAS20. Its square root produces exp(-(T-b)/(2h)), as stated,
not the stronger exp(-(T-b)/h).

Pairing the even linear increment reduces the gamma refit term to
the copied second curvature clock C/tau times
integral Q|u_2-u_1|. Cauchy--Schwarz gives FAS22. The reference
square difference is bounded using the same C/tau total quadratic
increment bound and the actual total-variation difference of
the two priors. The risk replacement is legitimate for finite
tagged measures by bounded squared-loss duality.

The remaining powers of h from the refit square root and the
total-variation term exceed
min(gamma_C,gamma_T). Thus they can be absorbed into FAS23 with
a sufficiently large finite polynomial copy exponent N.
The cap term keeps a sufficient polynomial h^-2 factor and its
weaker exponential. ASC's cap commutator is also covered.

Accordingly FAS23 includes the entire GTR collision/source/age
identity, with the correct direction partial_tau-partial_h.
It is a substantive full-current upper inequality at positive
parameters, for one unchanged actual law and original tag.

The native small-age fine face along a fast INCREASING schedule
does not align with this decreasing characteristic. Along
h+tau=L, the proved error bound tau^-N(L-tau)^gamma is not an
integrable fine-face estimate. FAS explicitly retains this
remaining obligation. No uniform Hölder theorem, global signed
closure, or arbitrary-law density consequence is established by
the audited note.

