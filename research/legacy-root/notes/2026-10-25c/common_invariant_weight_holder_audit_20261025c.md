# Independent audit of the common-invariant-weight Hölder mechanism

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen source, provenance, scope, and verdict

CANDIDATE_VERSION: `common_invariant_weight_holder_20261025c.md` (CIW),
first read at Git blob `5ccfc755c97da97a7942a184278bf89e04fb803d`.
The revised source, making the velocity-cutoff order in the weak chain
explicit, has Git blob `f959beb32d7a3d1829592ef7bb332c602b36dae5` and SHA-256
`6e2566cb57a2d630d1d2003f6d1d729699c211942217d5103af4bc86d45a3cb4`.
The complete initial source and revised global construction/comparison
passages were inspected; the hashes were verified from local bytes.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate LLM reviewer from the author,
assigned the complete candidate with particular attention to averaging,
rough-weight normalization, global existence/traces, and comparison.
This reviewer previously reconstructed the BSC and repaired BAH mechanisms
and their primary-source interfaces. The CIW Fourier and weak-chain
calculations below were reconstructed independently; root subsequently
communicated its own checks, which were not treated as a certificate.
No new agent, numerical test, or formal proof system was used. No source
or checkpoint file was edited by the reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED: CIW1--CIW6 with one common measurable
q(v), independent of t,x, bounded above and below by positive constants,
and invariant distributionally for every relevant frozen kernel outside
its allowed exceptional parameter null set. The same globally extendible
increment-even stable kernel hypotheses as stated are retained. The result
is a proper subclass theorem with constants depending on the weight only
through C_q/c_q. No invariant-weight existence theorem for general target
kernels is supplied. Weights depending on t or x, or weights without the
stated two-sided bounds, are not covered.

VERDICT: **NO_GAP_FOUND** in the revised complete subclass mechanism.

ISSUES / PRECISIONS: no material gap found. The revised velocity-cutoff
step is necessary because global vF in L2 is not an available estimate.
The chain argument must not commute the spatial/time mollifier through
the variable diffusion coefficients: its right side is the mollification
of qLF, and strong dual-space convergence passes that term. The global
construction is detailed below to make the trace and comparison interfaces
explicit. At no point is q assumed to multiply H^s or H^(-s) boundedly.

## 1. Weighted form without a rough multiplier theorem

Normalize q by c_q so 1<=q<=kappa. The weighted product identity gives

    E_q(f,g)+E_q(g,f)=integral q Gamma_K(f,g).

The BSC dyadic argument remains valid: its outgoing block estimate is
||q Lf_j||_2<=C kappa Lambda 2^(sigma j)||f_j||_2, and its mixed increment
bound uses only qK<=kappa Lambda |w|^(-d-sigma). Weighted balance exchanges
the two form inputs exactly as before. Hence

    |E_q(f,g)|<=C kappa Lambda ||f||_(dot H^s)||g||_(dot H^s),
    E_q(f,f)>=(lambda/2) integral integral |delta_w f|^2 nu(dw)dv.

The form therefore defines qL:H^s->H^(-s). This assertion has no division
by q in the dual space. In particular it neither defines a bounded
H^s-to-H^(-s) map L alone nor supplies velocity H^s regularity of qf.
The weighted Hilbert pivot L2(q dx dv) is legitimate because its norm is
equivalent to L2; this does not require q to preserve the form domain.
Transport is skew in that pivot since q depends on velocity alone.

## 2. Averaging lemma: resolvent and endpoint exponents

Extend g,H by zero outside [a,b]. For compact velocity tests the equation
Tg=H and the endpoint traces give

    i(tau+v dot xi)g_hat=H_hat
                +exp(-i tau a)g_a_hat-exp(-i tau b)g_b_hat.

Weak L2 endpoint traces suffice for this distributional identity. The
unbounded multiplier v causes no problem after pairing with a compact
velocity test. For |xi|>=1 set A=|xi|^(s/(1+s)) and
R=phi/[A+i(tau+v dot xi)]. Slicing in the xi direction yields

    ||R||_2<=C_phi |xi|^(-1/2) A^(-1/2),
    ||R||_(H^1)<=C_phi |xi|^(1/2) A^(-3/2).

The numerator derivative and inhomogeneous L2 term are no larger than
the displayed H1 bound because A<=|xi|. Support radius at most one
controls the transverse slices by C(d)||phi||_(C^1), independently of
the support center. Interpolation for 0<s<1 gives

    ||R||_(H^s)<=C_phi |xi|^(s-1/2) A^(-s-1/2).

Both the A g_hat term and the H_hat dual pairing are thus bounded by
C_phi |xi|^(-1/[2(1+s)]) times their stated L2/H^(-s) norms: direct
substitution of A verifies the exponent in each term.

For an endpoint term, Cauchy--Schwarz followed by integration in tau
gives precisely

    integral_tau |integral g_a_hat(xi,v)R(v)dv|^2 d tau
       <=||g_a_hat(xi,.)||_2^2
                    (pi/A)||phi||_2^2.

This uses the integral of [A^2+(tau+v dot xi)^2]^(-1), which is pi/A
for every v. With beta=s/[2(1+s)], |xi|^(2beta)=A cancels the endpoint
loss. Since s<1, this beta is no greater than the exponent available
for the g,H terms. Plancherel in t,x then proves the high-frequency
estimate. Low spatial frequencies use the direct Cauchy--Schwarz
bound on the moment and ||g||_2. This proves CIW3.2, with the claimed
center-independent C_phi control and no velocity regularity of g.

## 3. Recovering f and the space-only integrability gain

The normalized mollifier weights defining R_epsilon f are nonnegative
and have total mass one. Their density is at most kappa times the
ordinary mollifier. Jensen therefore bounds the squared reconstruction
error by a constant times

    kappa integral rho_epsilon(w)|f(v)-f(v-w)|^2 dw.

On its support, rho_epsilon(w)<=C epsilon^(2s)|w|^(-d-2s).
Integration proves CIW4.1; its stated kappa dependence is harmlessly
larger than the square-root dependence already sufficient here.

Apply the averaging lemma to the mollifier centered at v and integrate
over v in a fixed ball. Its C1 norm is at most C epsilon^(-d-1).
Dividing by S_epsilon q, between 1 and kappa, preserves every x-difference
estimate because the denominator depends only on v. Combining the
approximation error with the H_x^beta translation estimate gives

    ||delta_h^x f||_2
      <=C[epsilon^s ||f||_(L2 H_v^s)
                         +|h|^beta epsilon^(-d-1)N].

The selected epsilon balances the two powers and gives
gamma=s beta/(s+d+1)>0. Integrating the difference quotient with any
gamma'<gamma is legitimate: its small-radius power is
2(gamma-gamma')-1>-1, and large radii use L2. Thus f has the asserted
local-velocity L2_t H_x^(gamma') bound.

Take the ball slightly larger than B_R before multiplying by a smooth
velocity cutoff equal to one on B_R. The cutoff product estimate pays
its velocity H^s norm. Fourier comparison then bounds the joint
H^delta_(x,v) norm with delta=min(s,gamma/2)>0. Here delta<d, so Sobolev
embedding in n=2d variables gives L^{2n/(n-2delta)} in (x,v) at each
time. Interpolating that L2-in-time norm with L-infinity_t L2 gives

    p=2+4delta/n=2+2delta/d>2.

Indeed the resulting estimate is the product of the time-supremum L2
norm to power p-2 and the squared L2_t spatial Sobolev norm. Taking
the p-th root and using the elementary weighted arithmetic-geometric
mean bound gives the additive estimate in CIW4.3. No time Sobolev
embedding or velocity regularity of qf has been used.

## 4. Global weighted existence and traces reconstructed

At fixed n and epsilon>0, extend velocity-Dirichlet functions by zero
and use

    H=L2(q dx dv),
    V=H_x^1 intersect L_x^2 H_(0,v)^s(B_n).

This is a dense Hilbert form domain. Smooth compact basis functions
are dense because q gives an equivalent L2 norm. The time-dependent
form consists of E_q, epsilon times the weighted x-gradient pairing,
and the transport pairing. The latter is bounded on V since |v|<=n
and is skew on its diagonal. The diffusion plus viscosity is coercive
modulo the L2 term, with bounded measurable time coefficients. Finite
Galerkin systems therefore have absolutely continuous solutions; their
energy estimate is exactly CIW5.2. Passing in the linear form against
finite-span tests and using density gives the fixed-n,epsilon
variational solution. No compact embedding is needed for this linear
passage, and no q derivative occurs in its mass matrix or form.

Extend these solutions by zero in velocity and choose n increasing to
infinity and epsilon decreasing to zero. Their global L-infinity_t L2
and L2_t H_v^s bounds are uniform. For every compact smooth x,v test,
the weighted diffusion form passes weakly by its boundedness. The
viscosity term is at most sqrt(epsilon) times its uniformly bounded
energy factor times the test gradient norm and therefore vanishes.
For sufficiently large n the test is interior to B_n. The transport
term passes by weak L2 convergence because the test has bounded velocity
support. This produces the global equation

    T(qF)=qLF+qH0

in distributions, where qLF is precisely the form-defined dual function.

One can make the endpoint passage explicit. For a compact smooth test
psi, the time derivative of <qF_(n,epsilon),psi> is the sum of:

- a transport pairing with v.grad_x psi;
- the bounded form pairing -E_q(F_(n,epsilon),psi);
- the source pairing and the vanishing-viscosity pairing.

Each is bounded in L2(a,b), uniformly along the limit sequence, with
a bound depending on psi. Hence these scalar pairings are uniformly
equicontinuous in time. A diagonal subsequence on a countable dense
test family gives weak L2(q) time-continuous representatives of the
limit, including both endpoints. The uniform L2 bound extends the
continuity from compact tests to every weighted L2 test. Initial data
converge strongly, so the weak initial trace is G(a). Passing the
initial energy inequality on [a,t] and letting t decrease to a gives
limsup ||F(t)||_(L2(q))<=||G(a)||_(L2(q)). Combined with weak initial
convergence this proves the strong initial trace claimed in the
revised source. Endpoint weak traces have the uniform energy bound,
which is already sufficient for the averaging lemma.

## 5. Weighted weak chain, positivity, and comparison

The form has the positivity property

    E_q(W,W_+)>=E_q(W_+,W_+)>=0.

For smooth one-sided truncations with disjoint supports, the cross
term E_q(W_-,W_+) is nonpositive by pointwise positivity of K. Smooth
approximation and continuity of positive-part truncation in H^s,
0<s<1, pass this inequality to the energy domain. Coercivity supplies
the second inequality.

For the transport chain, smooth W in t,x only. This commutes with
q and v.grad_x. It does not commute with the measurable diffusion
coefficients: the exact mollified right side is (qLW)_epsilon. Since
qLW is in L2_(t,x)H^(-s)_v, these mollifications converge strongly in
that space. W_epsilon and its positive part converge strongly in
L2_(t,x)H^s_v, so their dual pairings converge without differentiating
or translating any coefficient.

Keep a smooth velocity cutoff zeta_R fixed during the transport
integration. It restricts v to a bounded set. Spatial cutoffs can then
be removed with flux error bounded by C R divided by the spatial
cutoff radius times the L2 energy; alternatively the mollified
spatial derivative is integrable on the whole space. After removing
the t,x regularization, send R to infinity. The convergence
zeta_R W_+ -> W_+ in H^s follows from the increment product formula:
the tail energy converges by domination and the cutoff-increment
error is bounded by C R^(-2s)||W_+||_2^2. The sector estimate passes
the dual term, and bounded monotone cutoffs pass the weighted L2 norm.
This order avoids any assumption that vW is globally L2.

Applied to W=-F, the nonnegative source H0 gives a nonpositive
contribution, and the initial negative-part norm is zero. Hence
F>=0. Applied to W=G-F, the source cancels and the same argument
gives G<=F. In the actual application G is a compact classical
convex truncation: its weighted inequality comes from smooth convex
approximations before taking the form limit. No previously formed
singular defect is multiplied by the rough q. Its support and local
regularity also make the needed transport pairings legitimate. The
strong initial trace obtained above supplies the zero initial
positive-part norm in the comparison argument.

The equality for F now has H=T(qF)=qLF+qH0 in the exact L2 H^(-s)
source space of CIW3. Since q is bounded, g=qF and both its endpoint
traces are L2 with the required bounds. Applying Sections 2--3 to
F and using 0<=G<=F proves CIW5.3. This avoids the unestimated
positive-defect-measure problem that direct averaging of a mere
subsolution would create.

## 6. Closing the stated subclass argument

The direct BAH cutoff G=(u+phi-1)_+ has the nonnegative L2 source
C delta^(-2)1_{G>0}. The newly proved local-velocity gain supplies
the same superlinear De Giorgi recurrence, since p>2. The repaired
BAH outgoing barrier remains applicable, and weighted positivity
comparison supplies its energy interface. The subsequent geometric
propagation, covering, and oscillation steps use no extra q regularity.

Under kinetic translation and scaling, the weight becomes
q(v0+rv). Its upper/lower ratio is unchanged, it still depends only
on velocity, and changing variables in its distributional invariant
identity proves the transformed identity. If a global x-domain
coefficient is needed for the comparison solution, freeze any one
good original parameter value outside the original region. Such a
kernel has the same common invariant q and stable bounds; this
extension changes none of the original local equations. A
translation-invariant replacement, which might not preserve q,
is not being silently used.

Finally, the compact-cylinder classical/weak interface and Euclidean
two-point conversion are those already audited in repaired BAH.
Every new norm comparison depends on q only through kappa after
normalization. Thus the candidate's target-shaped estimate follows
for the stated common-weight subclass, with no hidden multiplier,
coefficient-regularity, or changing-weight hypothesis. The original
target still lacks this common invariant weight assumption and is
not resolved by the conclusion.
