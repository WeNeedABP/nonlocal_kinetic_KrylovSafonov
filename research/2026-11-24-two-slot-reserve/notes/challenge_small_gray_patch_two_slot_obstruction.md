# A vanishing gray patch obstructs the unrestricted two-slot enhanced reserve

Date: 24 November 2026 UTC. Author: `/root/challenge`.
Identifier: **SGP38**. Version 1.
Status: written static counterexample, pending independent review. It refutes
the unrestricted static extension of QPW37 W7, even with two substantial
colored cohorts, vanishing gray mass, and a positive quadratic-envelope gap.
It does **not** construct the original native history, refute an inequality
restricted to that history, or refute the kinetic Hölder target.

## 1. Exact claim and the boundaries of the result

Use the same-prior quadratic envelope of QSE37,
`research/2026-11-23-selected-repair/notes/potential_quadratic_source_envelope_relative_gap_and_current.md`,
blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`, and QSL37's definitions
of its actual canonical receiving values. QPW37,
`potential_quadratic_envelope_normalization_and_parameter_window.md`, blob
`c337495c490be8db08d030dac395896bb9bb237f`, proposes the still-unproved
comparison

    P_Q(q)+C_0 k E_v(q)
      >= a_0 (p k)^beta kappa^(sigma-2) V_Q
                                      -C_1 p kappa^sigma M,       (1)

where beta=sigma/2. Its literal text permits restriction to its original
actual native optimizer. The result below addresses a strictly larger
static class; that distinction must remain in every use of this note.

**Static obstruction.** Fix 0<sigma<2 and any fixed positive coefficient
box q_*<=q<=q^*. There is no choice of positive a_0 and finite C_0,C_1
for which (1) holds for all finite priors, all smooth compact disjoint
features 0<=v_0,v_1<=1, and all even rows in that box, even after imposing:

- M=1 and two labeled cohorts of mass exactly 1/2;
- each cohort's own mean feature tends to one;
- the total native gray mass tends to zero;
- the envelope gap Q_k-int(v_0^2+v_1^2)dmu is bounded below by a fixed
  positive constant;
- the features are fixed powers v_i=u_i^alpha of smooth compact
  disjoint cutoffs, for any prescribed alpha>=2.

In fact the upper bound used below holds for **every** bounded even row.
Thus maximizing a raw Euler coefficient at this static configuration,
with any nonempty subset of these rows, cannot remove the obstruction.
Whether the original full native source constraints and original
zero-birth history can generate this configuration is left open.

## 2. Definitions and parameter order

Work in phase dimension two, with physical direction L=e_1 and observer
Gamma=p I_2. Thus kappa^2=1/p. Put m=2/p, c=(k+1)/k, and

    P=K_Gamma mu,
    A_i=K_Gamma(s_i^m mu), R_i=A_i/P,
    B_i=K_Gamma(R_i^(p-1)), J_i=K_Gamma(R_i^p).

The source vector s minimizes

    Q_k=c sum_i inf_s {int P^(1-p)[K_Gamma(s^m mu)]^p
                                    +k int(v_i-s)^2dmu}.

At every true receiving point its canonical value satisfies

    s_i+(B_i/k)s_i^(m-1)=v_i,
    pi_i=2c k(v_i-s_i),
    Psi=c sum_i[(1-p)J_i+p k s_i(v_i-s_i)+k(v_i-s_i)^2].

The complete physical current, rather than a frozen or separately
relaxed current, is

    P_Q(q)=1/2 int mu(dz) int q(z,h)
         [delta_h^2 Psi(z)-sum_i pi_i(z) delta_h^2 v_i(z)]
                                                |h|^(-1-sigma)dh.

Here delta_h^2 F=F(z+hL)+F(z-hL)-2F(z). Define

    E_v(q)=sum_i int mu(dz) int q(z,h)
                       |v_i(z+hL)-v_i(z)|^2 |h|^(-1-sigma)dh,
    V_Q=c p(1-p)sum_i int P R_i^p |L.grad log R_i|^2.

No copy is included in P_Q. The Fisher on the right is exactly the
one appearing once in QSE's deterministic covariance derivative.

Choose exponents

    max(0,2-2/sigma)<a<1,
    a<b<1-beta+a beta,
    k=p^(-a), G=p^b, epsilon=1/k.                         (2)

For sigma<=1 the lower bound on a is simply a>0. The interval for b
is nonempty because its length is (1-beta)(1-a). If desired one may
also choose a>1/2; Section 8 uses this optional choice. We let p tend
to zero through values p<=1/4 and G<1/4. At each p the receiving
collar is chosen first, then a transverse separation is chosen.
Both remain finite for every individual example.

## 3. The bad patch: a scaled, fully retained one-slot current

Fix a vector A=(A_1,A_2) with A_1 A_2 nonzero; A=(1,1) suffices.
Let

    mu_bad=G[epsilon delta_0+(1-epsilon)delta_A].

At the rare point 0 take v_0=1 and v_1=0. At A both features vanish.
Along the entire physical line A+hL both remain zero. Along hL the
first feature equals one for |h|<=R and vanishes for |h|>=2R, with a
smooth transition; the second is zero. A transverse cutoff separates
these two lines. All receiving values, including the true zero values
outside the collar, are retained.

The required bad-patch calculation is MRS37, Sections 2--4,
`potential_moreau_rare_sheet_and_complementary_credit.md`, exact blob
`63f163affbac696f8a199e5fdafab0bc5359dc3a`. For clarity its load-bearing
steps are reconstructed here. Write K_0=K_(pI)(y), K_A=K_(pI)(y-A),
P_bad/G=epsilon K_0+(1-epsilon)K_A, and

    a_p=int (epsilon K_0+(1-epsilon)K_A)^(1-p)
                                                    (epsilon K_0)^p.

Gaussian affinity and subadditivity give

    epsilon^p(1-epsilon)^(1-p) exp(-(1-p)|A|^2/2)
       <=a_p
       <=epsilon+epsilon^p(1-epsilon)^(1-p)
                                      exp(-(1-p)|A|^2/2).

Thus a_p tends to D_A=exp(-|A|^2/2)>0. At the sole active source,
strict minimization of a_p s^2+k epsilon(1-s)^2 gives

    s_*=1/(1+a_p),       chi_*=k a_p.                 (3)

For theta=(1-epsilon)K_A/(epsilon K_0+(1-epsilon)K_A),
L.grad log R_0=-A_1 theta/p. On each bounded Gaussian noise ball
around A, theta tends uniformly to one, while the weighted power
mass tends to s_*^2 D_A. Its total mass tends to that same value.
Consequently the exact complete-copy Fisher satisfies

    p V_Q,bad/G -> c_A:=A_1^2 D_A/(1+D_A)^2>0.        (4)

There is a uniform all-mark upper bound

    |P_Q,bad(q)|+k E_v,bad(q)
          <=C G[I_sigma(p)+R^(-sigma)],             (5)

    I_sigma(p)=1                 if 0<sigma<1,
                log(e/p)         if sigma=1,
                p^(1-sigma)      if 1<sigma<2.

Here C depends on sigma, A and q^*, not on p,k,R. To check (5), the
negative-power test is explicitly

    R_0(y)^(p-1)=s_*^(2-m)
       [1+((1-epsilon)/epsilon)
                    exp(A.y/p-|A|^2/(2p))]^(1-p).

Its log first and second physical derivatives are bounded by C/p
and C/p^2. The same bounds hold after Gaussian backprojection.
On the native plateau, implicit differentiation of the exact source
equation gives |s_h'|<=C and |s_h''|<=C/p. Indeed, for u=log s_h
and ell=log B,

    u'=-[(1-s_h)/(s_h+(m-1)(1-s_h))]ell',

and the derivative of the displayed fraction with respect to s_h
is minus the reciprocal square of its denominator. The fraction
itself is at most 1/(m-1). These facts prove both derivative bounds.
The matched raw test at the rare line has first derivative O(k)
and second derivative O(k/p). The rare prior weight epsilon=1/k
cancels k. At the gray line only c(1-p)J remains, with derivative
bounds C and C/p. Global boundedness handles |h|>=1. Hence

    int (mu_bad/G)(dz)|delta_h^2 Psi(z)|
                         <=C min(|h|^2/p,|h|,1).

Integration over (0,p), (p,1) and (1,infinity) proves the I_sigma
term. The material subtraction is nonzero only outside the true
rare collar and costs C R^(-sigma); the native energy has the same
bound after its k multiplier. This establishes (5) for every
bounded even row, before making any row selection.

## 4. A distant two-color block supplies a fixed gap without physical Fisher

Take a fixed transverse separation B_perp>0 and a large translation
T>0. Add

    mu_good=(1/2-G)delta_(0,T)+(1/2)delta_(0,T+B_perp).

Only color 0 is active at the first point and only color 1 at the
second. Each own feature equals one on its physical plateau |h|<=R
and vanishes outside |h|>=2R. The disjoint transverse cutoffs ensure
all other feature values along these two lines are zero. Together
with the bad block this gives two smooth compact disjoint features.
Choose the underlying cutoffs first and raise them to any fixed
alpha>=2 if the literal form v_i=u_i^alpha is required.

Consider this good block in isolation. Every Gaussian mixture term
has the **same physical factor** exp(-y_1^2/(2p)). Thus both R_i,
their backprojections and their canonical source values on an own
plateau are independent of the physical source coordinate. Its
physical Fisher is exactly zero. Its raw and material current are
exactly zero for |h|<=R, for every row. The full tails satisfy the
safe bound

    |P_Q,good(q)|+k E_v,good(q)<=C k R^(-sigma).       (6)

The envelope gap is nevertheless positive. For masses w_0,w_1
and M_good=w_0+w_1, the isolated color coefficients satisfy

    a_i=int P_good^(1-p)(w_i K_i)^p
          ->w_i+w_(1-i) exp(-B_perp^2/2).

This follows by restricting to fixed Gaussian balls about the two
distinct atoms and then using the corresponding cross-affinity
upper bound. At each own source the optimum is
`s_i=k w_i/(a_i+k w_i)`, and its exact gap is

    Q_i-w_i=[k w_i/(a_i+k w_i)](a_i-w_i).

Since w_0 tends to 1/2 and w_1=1/2, the total good-block gap tends to

    exp(-B_perp^2/2)>0.                               (7)

The large common translation T does not change this isolated
calculation. It separates the good block from the bad one without
changing their internal observer geometries.

## 5. Separation lemma for these actual variational objects

At every fixed p,k,G,R, send T to infinity. Then the following
statements hold for the **single** prior mu_bad+mu_good and its
single QSE optimum:

1. The envelope values converge to the sum of block values, and
   every positive atomic source amplitude converges to its block
   optimum.
2. At every prior source, the complete paired physical receiving
   coefficient converges in L1(|h|^(-1-sigma)dh) to the matching
   block coefficient. This convergence is uniform after multiplying
   by any q in the fixed box.
3. The full physical Fisher has liminf at least the bad-block
   Fisher. No cancellation of Fisher between colors is possible.

Here are details needed to avoid treating separated Gaussian sectors
as already independent. For any two blocks and any source amplitudes
0<=s_i<=1, write P=P_1+P_2 and A_i=A_i,1+A_i,2. Hölder and power
subadditivity give

    sum_b int P_b^(1-p) A_i,b^p
      <= int P^(1-p)A_i^p
      <= sum_b int P_b^(1-p)A_i,b^p
                         +sum_(b!=c)int P_b^(1-p)P_c^p.

Each cross term is bounded by a finite sum of Gaussian affinities.
For equal covariance pI these are constant mass factors times
exp(-(1-p)|z_b-z_c|^2/2). They tend to zero uniformly in all source
amplitudes. The quadratic penalty already adds by blocks. Uniform
value convergence and strict convexity of the finite source program
therefore imply convergence of the unique source vector. Its active
coordinates have positive limits.

For a locally active color, use its own atomic Gaussian as a lower
bound for A_i. For any remote base atom z_l, an active source z_j,
and a physical displacement hL, the elementary Gaussian integral is

    int K_(z_j+hL) K_(z_j)^(p-1) K_(z_l)^(1-p)
      =exp[-(1-p)|z_l-z_j|^2/2
                          +(1-p)h L.(z_l-z_j)/p].     (8)

The physical coordinates of all atoms stay bounded as T grows,
whereas the between-block transverse distances diverge. The same
decay holds with the degree-one and degree-two physical Gaussian
polynomials needed for derivatives in h. Formula (8), subadditivity
of P^(1-p), and dominated convergence on the local terms establish
local C2 convergence of B_i along each active receiving line. The
J_i convergence follows directly from 0<=R_i<=1 and Gaussian
domination, also with its first two physical derivatives. At an
inactive receiving line s_i=0, so only J_i is needed. Implicit
source differentiation then yields local C2 convergence of the
matched test Psi and its material completion.

For the stable passage, local C2 convergence pays the singularity
at h=0. On every fixed annulus it gives uniform convergence. The
global bounds |Psi|<=c(2+k), |pi_i|<=2(k+1), and 0<=v_i<=1 give a
uniform integrable tail for |h|>1. Split at a large fixed radius
and then let that radius grow. This proves the stated L1 paired
convergence, with all receiving tails kept. It also proves the
uniformity in bounded rows; no continuity of a selected row in T
is assumed. Finally, on a bounded output ball near the bad block,
the Gaussian mixtures, their derivatives and the optimized source
amplitudes converge locally. Nonnegativity of Fisher and Fatou's
lemma give the asserted liminf.

## 6. The diagonal family and failure of the static inequality

At each p choose a finite R=R_p so large that

    k R_p^(-sigma)<=G.

Then choose a finite T=T_p so large that the separation errors in
Section 5 are at most G in the full current and at most half the
bad-block Fisher in its lower bound. Also retain a fixed fraction
of the positive good-block gap. This diagonal order is legitimate
for a claim uniform in support, prior and classical-stage geometry.
It is **not** asserted to be the legal original native stage order.

For all sufficiently small p, uniformly in every bounded even row,

    |P_Q(q)|+k E_v(q)<=C G[I_sigma(p)+1],
    V_Q>=c_A G/(2p),
    Z:=Q_k-int(v_0^2+v_1^2)dmu>=z_*>0.                (9)

There is exactly one global prior and one variational optimum at
each finite p; separated block expressions were used only to choose
an honest approximation with the displayed errors.

The native gray mass is exactly

    G_native=int(1-v_0-v_1)dmu=G(1-1/k).

Give the entire bad block and the first good atom label 0, and the
second good atom label 1. Each labeled cohort has mass 1/2. Their
own mean heights are respectively `1-2G(1-1/k)` and 1. Thus both
cohorts satisfy any fixed near-one mean threshold for small p.

Since kappa^2=1/p, the positive term proposed in (1) is bounded below
by a fixed positive multiple of G k^beta. But (2) gives

    [I_sigma(p)+1]/k^beta ->0,
    [p kappa^sigma]/[G k^beta]
                 =p^(1-beta-b+a beta) ->0.           (10)

The first limit is immediate for sigma<=1; for sigma>1 it is exactly
the restriction a beta>sigma-1. Therefore (9)--(10) contradict (1)
for every fixed a_0>0 and finite C_0,C_1. The contradiction is uniform
over the row box and does not omit any covariance term or tail.

For a concrete admissible choice, take sigma=1, a=1/2, b=5/8.
Then the desired positive term has order p^(3/8), the complete
current/energy upper bound is O(p^(5/8)log(e/p)), and the advertised
mass error is O(p^(1/2)). All examples retain a fixed positive gap.

## 7. The smallest forced instantaneous gray correction and its clock

Suppose a static variant of (1) adds a negative term

    - e(p,k) kappa^sigma G_native.

On the family above, any e(p,k)=o((p k)^beta) still leaves the
contradiction. Thus a gray correction capable of covering this
mechanism must have at least the order

    (p k)^beta kappa^sigma G_native.                  (11)

This is a necessary scale from one family, not a proof that a
correction of that size suffices universally. It is already smaller
than the crude k kappa^sigma G_native correction, so using only the
crude correction is not required to see the clock obstruction.

Under QPW's covariance, eta=pk and
`kappa^2=K_sigma/(eta A_scale tau^(2/sigma))`, the scale (11) becomes
a fixed structural multiple of G_native/tau. An available bound
G_native<=C/H alone then permits an integrated error of size

    (C/H) log(tau_coarse/tau_fine).

For QPW's declared logarithmic band O(H log H), this bound is
O(log H), not a quantity tending to zero. This statement concerns
what the available estimate can prove; it is not a lower bound for
the error on an original native history that has not been built.
Closing the route therefore needs a stronger actual-history
payment, a cancellation, a sharper gray profile, or a different
comparison. Small instantaneous gray mass by itself is insufficient.

## 8. Optional local score check: the bad part is almost affine

At the rare source in the isolated bad block, its actual conditional
Euler output law has density

    rho(dy)=P_bad(y)^(1-p)(epsilon K_0(y))^p dy/a_p

after removing the common mass factor G. Its physical score is
`D log R=-A_1 theta/p`. Directly,

    E_rho(1-theta)
      =epsilon^(p+1)/a_p int K_0^(p+1)P_bad^(-p)
      <=epsilon/a_p.

Here P_bad in this formula is normalized to mass one. Hence
Var_rho(theta)<=epsilon/a_p=O(1/k), while E_rho(theta) tends to one.
The source response is chi=k a_p. Thus the bad Fisher is largely a
conditional score mean rather than a large within-source variance.

For reference, QRH37's exact constant-row local decomposition with
an allocated source penalty K is

    H_K=p(1-p)int C Var_rho(D log R)
       +p^2(1-p)int C [(K+chi)/(pK+(2-p)chi)]
                                             |E_rho D log R|^2.

For K comparable to k, the bad block has H_K/V=O(p+1/k).
Choosing also a>1/2 makes this o(pk). This verifies directly that a
naive local pk improvement cannot handle this gray patch. The full
stable failure proved above does not rely on the local calculation.

## 9. Remaining native obligation

The construction has exact smooth true receiving fields, full stable
tails, one actual same-prior optimizer, two substantial tagged
cohorts and arbitrarily small gray mass. It has not been derived from
the original classical contradiction sequence or its native zero-birth
law. In particular the chosen collar and transverse separation may
depend on p in a way unavailable to that geometry. The literal source
inequality, chain-birth term, full material forcing and temporal
creation of the gray block have not been verified.

Accordingly the original restricted QPW premise remains OPEN. What is
now excluded is proving it by a uniform static two-slot argument using
only the stated prior/feature bounds, a positive gap, and a vanishing
gray mass. The next executable test is to determine whether the
original native ledgers preclude this small isolated gray block or
pay (11) on its same actual history without its critical 1/tau loss.
