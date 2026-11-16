# Independent audit: native low-order product cross trace

Date: 16 November 2026 UTC. Reviewer: `/root`.

Frozen target: `../notes/native_low_order_product_cross_trace_from_fidelity.md`,
PCF26 v1, Git blob **04313bd31886cab2982c16b73f21984c629cb22f**.

Verdict: **NO_GAP_FOUND in PCF5--6, PCF16 and the literal native
consequence PCF17, in dimension one and 0<sigma<1.** I read the complete
proof and reconstructed the coarse-energy substitution, first-difference
fine-mark estimate, two summations, terminal weighting, and native source
identification. The result concerns the declared constant-reference
propagator. It does not establish the corresponding estimate for the
actual variable-row future or the whole HVR commutator. This is written
mathematical review, not formal verification.

## Exact coarse source

For rho<=|w|<=1 the Student shift ratio is bounded; for |w|>1 the
Levy density is bounded by a constant times the Student density. Splitting
the convolution according to which of |u-w| and |w| is at least |u|/2
therefore proves PCF7 on the complete tail. No receiver cutoff is used.
The binary inequality (a-b)^2<=|a-I|+|b-I| holds for both I=0 and I=1.

Multiplication of the natural receiver and row cancels the ground at
the sender exactly: eta_g(v)Q(v,w)=r(v)q(v,w)g(v+w)/a_*.
The outgoing part of the binary bound is controlled by the truncated
natural rate C rho^(-sigma). For the receiving part the substitution
u=v+w leaves the source gate and immutable bit unchanged and gives the
Student convolution of r. Both terms are paid by the SAME literal
receiving error delta. Thus PCF9 has neither a source-prior replacement
nor an instantaneous full-energy premise.

GPE26, independently reviewed at b4c7a1bc7a69296f96a3c50a041e7f272d06b52a,
applies because eta_g Q is uniformly bounded and the source gate is
bounded. Its global L2 estimate gives PCF10, including all coarse marks.
This use needs the actual complete energy only on |w|>=rho, where it is
finite and bounded by PCF9.

## Fine marks and complete spatial summation

At fixed physical mark the source is an arbitrary bounded label under
a fixed bounded receiver. ACP's actual stopping count and common-source
age Fourier expansion give PCF11 with radius r_N. For |Nbw|<=1 the
first difference exp(ihkw)-1 and its required scaled-age derivatives
all cost C Nb|w|. For larger marks its two terms are exact constant
receiver shifts, for which the zero-order bound is uniform. The label
may depend on the mark and the full parent path throughout. No evenness
of that label is needed or asserted.

Integrating min(Nb|w|,1) over |w|<rho gives both bounds in PCF12.
Their finiteness at zero requires sigma<1. In particular the proof
correctly avoids applying a second-difference estimate to a general
cross label. With b=b_N z and R=rho N^(1/(1+sigma)), the prefactor is
N^(-gamma), gamma=(1-sigma)/(2(1+sigma)), and both remaining dyadic
series are summable at zero and infinity. Taking the smaller of their
two complete sums proves PCF13.

Below N_rho=rho^(-(1+sigma)), the squared block bound is
C rho^(2(1-sigma)) N^(2gamma) log(eN); above it the squared bound is
C N^(-2gamma) log(eN). Each geometric sum is bounded by
C rho^(1-sigma) log(e/rho). This is a genuine spatial Plancherel sum,
not an inference from uniformly bounded blocks. The elementary low
frequency bound costs rho^(1-sigma) in norm and is smaller. Applying
the same estimate to a shrinking fine-mark interval proves strong L2
cutoff convergence.

For the native cross source, taking eta=r leaves the label
alpha q g(v+w) Delta U/a_*, which is bounded by structural parameters.
This is an exact factorization of the natural source; the actual
natural parent and its canonical drift remain those used by ACP.

## Terminal weight and native composition

For a fixed terminal frequency xi, WAC's W^{2,1} age-kernel estimate
is uniform in xi after absorbing its polynomial factors into the
stable exponential. Multiplying by exp(ihkw)-1 gives the same fine
mark estimate. The extra exp(i xi v) is a fixed source phase, so it
does not disrupt the common input in the intercept identity.
The other part of the exact split costs |xi| rho^(1-sigma) and uses
WAC's zero-order age sum N^(-1/2) log(eN)^(3/2). Its squares sum over
spatial blocks. Both low frequency terms follow directly on the finite
time strip. Minkowski under G0+G1<infinity proves PCF16; the Student
ground satisfies these Fourier integrability conditions.

NLA19 is precisely the full receiving integral in PCF2 for genuine
constant-rate natural resets. It retains one normalized first-source
cohort, its immutable bit, observed birth coordinate, common harmonic
field and fixed later reward. Its bound is C d_j. Conditioning at a
birth preserves ACP's upper-activity constants; when integrating the
finite birth mixture one can keep the SAME cutoff rho=d_j throughout
and use Cauchy--Schwarz on the coarse term. Thus no conditional small
mass is divided out and no unproved nonlinear averaging is required.

At delta=0, PCF5 and rho down to zero imply F=0. At positive delta
the choice rho=delta gives the claimed power; it need not be optimal.
The same statement holds for bounded signed relative labels. Source
division by g still changes the test increment to Delta(phi/g), and
HVR's transport and actual nonproduct propagation terms remain unpaid.

## Review independence and dependency scope

The author supplied the coarse/fine cutoff mechanism and its proof.
Root had earlier suggested investigating moving actual parents and
discussed radius choices in ACP/WAC; these dependencies now also have
the separate Fourier review 9c23158b5f33beffff50ac11692d0086eb3fd655.
The present review reconstructs PCF's new composition rather than
asserting an independent origin for its underlying research direction.

