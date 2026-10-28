# Independent reconstruction of log-periodic entropy and communication

Date: 2026-10-28. Reviewer: `/root/mixed_current`, separate from the author.
CANDIDATE_VERSION: `entropy_approximation_log_periodic_entropy.md`,
Git blob `7889a684e44c9703589e8abe30d22333e194ab45`.

PROVENANCE: read the complete candidate and independently reconstructed
its new atomic-channel estimate. AE4--AE5, the scalar triangular smoother
and entropy rectangle, EAD3, ARE, and RCE were read and reconstructed in
the preceding audits; the constant-reference Hou--Zhang score source was
reopened during the ARE audit on this date. This audit is mathematical
review, not formal verification.

SCOPE: LPE1--LPE7 for one fixed global logarithmic period P in (0,P0],
uniformly down to P=0 interpreted as the angular class; the actual-law
square remainder and deterministic correction; conditional-restart
communication. A classical compactness/realization theorem for this
coefficient class is a separate interface and is not inferred here.

VERDICT: **NO_GAP_FOUND** in the stated scope.

## 1. Polar disintegration has the claimed normalization

Writing w=exp(q)theta gives

    nu(dw)=exp(-sigma q) dq dtheta.

Partitioning the real q-axis as q=a+jP, 0<=a<P, j in Z, proves LPE2.2
by an ordinary countable partition and Tonelli. The geometric channel
has half the mass r_j^(-sigma) at each of its two signed marks.
Integrating its centered generator over the full sphere and a gives
the original symmetric stable generator. For the minimum-weight
coefficient energy, the negative-mark integral equals the positive one
after translating the phase integration variable. Thus the one-sided
definition in LPE2.1 has exactly the symmetric energy normalization.

The number of geometric marks in [cR,CR] is at most
1+log(C/c)/P. Each weight there is at most c^(-sigma)R^(-sigma).
For the complete channel, choose the last mark below one and sum the
two geometric series with exponents 2-sigma and -sigma. The sum of
r_j^(-sigma)min(1,r_j^2) is bounded by C_sigma(1+1/P), uniformly in
the phase a. Hence the channel is a legitimate symmetric Levy generator
and its fixed-smoothing smooth-test L1 bound is integrable over a.
No uncountable exceptional-radius point evaluation is hidden: the
coefficient identity holds for almost every a and simultaneously for
all j after discarding a null set, since j is countable.

## 2. The atomic short-mark argument does not sample an integrated bound

Fix a single mark r_j theta. In the two-edge endpoint-minimum inequality,
average the intermediate mark q uniformly over B(r_j theta/2,r_j/8).
The first edge has density at most C r_j^(-d); reversing and translating
the second edge gives a density with the same bound. Both edge lengths
lie in [3r_j/8,5r_j/8]. Multiplying by the channel weight and summing
over j produces the density

    C sum_j r_j^(-d-sigma)
                      1_{3r_j/8<=|q|<=5r_j/8}.

For fixed q only marks in [8|q|/5,8|q|/3] contribute. Their number is
at most C(1+1/P), and each summand is at most C|q|^(-d-sigma).
This proves LPE3.2 as a measure domination, not a point-sampling
claim about a radial integral.

If r_j<=h^(1/sigma), both edges are short enough for the triangular
kernel's global vertical score to give one local density-ratio constant.
That converts each ordinary p_h-weighted edge cost to its endpoint-
minimum cost. The scalar shear-path inequality then controls the
resulting isotropic minimum energy by F_(B_h). Its h integral is bounded
by the posterior variance drop of this ONE frozen label. The factor
C(1+1/P) is the only extra price.

Signed bounded labels cause no problem: translating the label by a
constant leaves every displacement and variance drop unchanged. The
drop is at most Var_mu(f), in particular at most the square of the
range. This also covers a constant label, for which all costs vanish.

## 3. Every long atomic mark is paid before summation

In the kth dyadic long-mark shell, AE4's common-observation argument
applies to each individual displacement. The transition from h to
ell_k=4*2^(k sigma)h contains a fixed scaled positive kinetic density;
its overlap with any displacement in this shell is uniformly positive.
The minimum-weight displacement cost is therefore at most
C(R_h-R_(ell_k)), independently of the radial phase.

The entire geometric-channel shell mass is bounded by
C(1+1/P) h^(-1)2^(-k sigma). Multiplying these two estimates gives
LPE3.4. For Q>=1 and positive epsilon,

    int_epsilon^1 (R_h-R_(Qh)) dh/h
      = int_epsilon^(Q epsilon) R_h dh/h
                                  - int_1^Q R_h dh/h
      <= Delta log Q.

The formula remains valid when the endpoint intervals overlap. Its
nonnegative left side passes to epsilon=0. Summation is legal by
Tonelli, and sum_k 2^(-k sigma)(log 4+k sigma log 2) converges. This
proves the complete atomic-channel estimate LPE3.1 for every sigma>0.

Finally the same coefficient label A(.,theta,a) is reused at every
mark exp(a+jP). Integrating its variance budget over phase gives
P(1+1/P)=P+1. This is uniform for 0<P<=P0. It is not an appeal to
a finite partition with a growing number of independent label costs,
and it imposes no radial phase regularity.

## 4. Exact actual-law entropy and the deterministic correction

The posterior full multiplier after subtracting the elliptic reference
is b_(theta,a,h)+d(t,w)-c+R_(w,h). For the fixed physical mark w, the
deterministic correction d(t,w)-c is constant in the observation point,
so its displacement is identically zero. The full actual multiplier,
not either summand, supplies the lower bound in the scalar pair
inequality. Splitting the coefficient error introduces only a factor two.

The periodic part is paid by Sections 1--3 after its exact disintegration.
The residual posterior uses the same triangular kernel and the same
actual prior. Its squared displacement is bounded by
C min(1,|w|^2 h^(-2/sigma)) E|r_w|^2. Integrating h gives the exact
critical weight min(1,|w|^sigma), hence C E_r. No Hilbert factorization
of the continuum of phase labels is claimed or needed.

At fixed positive smoothing cutoff, the convolved full-kernel generator
has the L1 bounds required by the weak equation and the characteristic
chain rule. The periodic decomposition has the integrable channel norms
checked above. The positive scalar entropy avoids any lower physical-
time entropy problem: the terminal edge is nonnegative, the initial
smoothing edge is integrable in h, and the h=1 edge is bounded. The
auxiliary entropy derivative is paid by the positive M_h dissipation.
The coefficient error is uniformly bounded by C(T+E_r), which proves
the claimed rectangle estimate. Approximate-identity convergence and
convex lower semicontinuity give absolute continuity of the actual
phase occupation and LPE1.3.

The lack of an explicit dependence on ||d|| in LPE1.3 is harmless:
the physical generator uses the bounded full multiplier, and d has
zero posterior displacement. Its possible contribution to a squared
label moment is already inside the explicitly charged E_r. For fixed-h
domination one can equivalently write Delta R_w as the displacement
of the posterior of k_w-A_(theta,a), since the deterministic d cancels.

## 5. Predictable references, scaling, and communication

For P>0 the angular/phase field is a bounded random variable in the
separable space L2(S^(d-1) times [0,P)). Conditional expectation retains
its uniform pointwise bound, evenness, and the same periodic extension.
Conditional Jensen in the residual weighted L2 space decreases E_r or
the pathwise global row budget. This is an averaging of the actual
one-time forward equation, not a replacement of the predictable path
compensator by a Markov coefficient.

Initial-event conditioning at a deterministic restart preserves the
actual stable characteristics and the uniform row bound without a
factor depending on the rarity of the event. Kinetic dilation rotates
the phase a by log r modulo P, preserving its measure, global period,
and field bound; the logarithmic residual norm is invariant. Thus the
conditional entropy constants used in RCE are uniform at every small
kinetic scale. With this input the already audited confinement,
kinetic density-point, and tagged-full-support argument applies exactly
as stated in LPE7.

The removed LSP channel enters as d=-J/nu. It costs no posterior
variation even if its global logarithmic square integral diverges at
large radii. The actual residual lower bound remains positive and is
the bound used in both entropy and communication.

ISSUES: no repair requested. A closure argument allowing periods P_n
to vary across a classical failure sequence must separately retain the
period constraint in its relaxed reference controls; LPE itself only
needs one period for each law and supplies the required uniform
constants. The unrestricted target is not settled by this proper class.
