# Independent audit of the convex pair-trace identity

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_monge_ampere_pair_trace.md`, exact blob
`40606a4bcf0eaaebfd3cce6aa381a45f7371b674`.
Verdict: PASS in the stated genuine square-integrable-martingale scope.
The global spatial projection in MAP3 is valid; the argument below
supplies the missing explicit uniform tail estimate.

## MPA1. Potential, Hessian, and regularization

For X'=V with V a genuine square-integrable martingale, spatially
smooth the hinge in U(t,x)=E(x-X_t)_+. Differentiating once in t
gives -E[V_t h'(x-X_t)]. The product rule has no quadratic
covariation term because h'(x-X_t) is continuous finite variation.
The martingale term has zero mean and the remaining derivative is
E[V_t^2 h''(x-X_t)]. This proves the three Hessian entries
(P,-J; -J,mu), including the temporal entry without any free affine
term. The matrix is a positive measure, so U is jointly convex.

Under the bounded-jump auxiliary law, V is L2-continuous at
deterministic times. Bounded smooth spatial convolution then makes
the three moment entries continuous, and hence U_e is C2 in (t,x).
For P_e, use L2 continuity for V_t^2-V_s^2 in L1 and bounded
convergence against V_s^2 for the remaining position increment.
Thus no continuity of the original measurable row is needed.

The determinant expansion gives exactly one half of the symmetric
independent-pair formula with (v-v')^2. It is nonnegative. The
uniform-in-x estimate |U_e-U|<=C_eta e proves local uniform
convergence, so Alexandrov weak continuity applies along the full
sequence. It identifies this full symmetric spatially mollified
pair trace, as MAP carefully states; it does not identify arbitrary
velocity-truncated one-sided tube sequences.

## MPA2. Quantitative spatial tightness and the constant 1/4

Fix a finite time interval [0,T], with the identity interpreted on
its interior. Let

    M=sup_(0<=t<=T)E|V_t|<infinity,
    Z=sup_(0<=t<=T)|X_t|,
    p_R=P(Z>R-A),

where supp eta is contained in [-A,A] and 0<e<=1. One has
E Z<=E|X_0|+integral_0^T E|V_t|dt<infinity. Also

    |(U_e)_t|<=M,     0<=(U_e)_x<=1.

If x>R, then (U_e)_x lies in [1-p_R,1]; if x<-R it lies
in [0,p_R]. The gradient image of either spatial tail therefore
lies in a rectangle of height 2M and width p_R. By the defining
gradient-image formula for the Monge--Ampere measure, for every
interior time interval I,

    MA[U_e](I x {|x|>R})<=4M p_R ->0,              (MPA1)

uniformly in e<=1. Markov's inequality even gives O(1/R) when
R>A. This proves the required spatial tightness. It does not rely
on a density estimate or an unproved trace bound.

Set k_e=eta_e*check(eta_e), and choose
F_e=k_e*(|.|/2). Then F_e''=k_e, |F_e'|<=1/2, and
|F_e-|.|/2|<=C e. For the independent-pair martingale W and
continuous finite-variation difference D, the same product rule
gives in time distributions

    (E F_e(D_t))''=E[k_e(D_t)W_t^2].

The spatial integral of the regularized determinant is one half
of this expression. Hence its time projection tends to C''/4,
where C(t)=E|D_t|. Local MA convergence plus MPA1 permits spatial
exhaustion and proves the claimed exact identity

    pi_t# MA[U]=(1/4) C''.

In particular C is convex. The convexity also follows directly
from the nonnegative distributional second derivatives above.

Primary theorem checked directly during this audit: Trudinger and
Wang, *The Monge-Ampere equation and its geometric applications*,
Handbook of Geometric Analysis I (2008), author's PDF,
https://maths-people.anu.edu.au/~wang/publications/MA.pdf,
Section 2.2, printed pp. 10--11: (2.2) is the normal-image
definition, (2.3) its C2 determinant formula, and Lemma 2.2 is
local-uniform weak continuity. No regularity theorem for a
Monge--Ampere equation is imported.

## MPA3. Scope and obstruction checks

The clipping defects in MAP8 are both present: clipping changes
the velocity in the continuity equation and creates L_K psi in
the momentum current. Thus clipped moments cannot silently be
substituted into the Hessian calculation. The source correction
P-I_x S has the stated minus sign.

In the two free populations, the smoothed determinant is exactly
(1/4)p_e(x)(m_t*eta_e)(x), since J_e=P_e=(m_t*eta_e)/2.
Uniform approximation of smooth p and weak convergence of the
Cantor factor give MA[U]=(p/4)dt m_t=(p/2)mu_s. The field
1_(C+t)(x) is a whole occupation graph because the smooth
population gives zero mass to the shifted Cantor set. All velocity
entropy sources vanish, since both velocities are constant.

Consequently exact rank-one Hessian density with respect to
occupation does not force MA[U] to vanish or to be singular
relative to occupation. The example is explicitly a zero-noise
diagnostic, not an actual stable lower-floor law. Finally,
pi u_x=det(D2U_e) u_x/p is an algebraic identity only; none of
the established positive curvature bounds controls its signed
multiplier u_x/p. That is a real remaining interface, not a
consequence of the convex-potential representation.
