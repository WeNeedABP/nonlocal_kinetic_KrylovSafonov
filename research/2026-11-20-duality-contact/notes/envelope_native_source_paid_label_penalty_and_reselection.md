# LSP35 — A native source-paid label penalty controls actual barycentric reselection

20 November 2026. Author: `/root/envelope`.
**Auxiliary theorem; independent audit requested.** The unrestricted target
remains open. The two target labels below generally produce different
center rows and different laws.

Inputs: OAC35, exact `ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`, with
root audit `5da8634e405989a84461d3b1fb84ed486cf649b3`; OLS35, exact
`45b22e8f62932002479e0771cd2141f33fc4214b`, with independent audit
`6c4a6dbdbb614a67455cf7ad5e7d2891e1fb794f`; the original native composition
identities in NLR35 v2 and PSG35. The present construction uses a quadratic
penalty AFTER taking the mean label. It is not an affine label feature
at each atom and is not a replacement of the original source by a
mean-center equation.

## L1. Joint field/label source hypotheses

Use OAC's kinetic material derivative `D`, original paired generator,
transported convex penalty q, and finite time interval. Let F and ell
be global bounded classical fields, with

    0<=F<=M,       0<=ell<=1,
    D F+L_k F<=A-B,
    |D ell+L_k ell|<=a+epsilon B,
    Gamma_k(ell):=integral |Delta_w ell|^2 k(w)nu(dw)
                                      <=epsilon B.      (L1)

Here `B>=0` is continuous, `A,a,epsilon>=0`, and the SAME original even
row belongs to `[lambda,Lambda]` throughout. Assume the global finite
velocity derivative bounds required in OAC for both F and ell. The
material derivative bounds need only be local except where a finite
stage global upper bound is used for the localization argument.

The point of (L1) is its joint source information. A generic bounded
label does not satisfy it with small epsilon. The actual native smooth
plateau composition satisfies this type of estimate with
`epsilon=O(alpha)` and a separately paid source a. A literal nonnegative
native union construction and its global source localization must be
specified before invoking this theorem for the native expanding boxes.
They are not assumed from the signed raw union alone.

Fix a target label `i in {0,1}` and a penalty strength `kappa>0`, with

    kappa epsilon<=1/3.                                (L2)

The source `kappa a` is retained; it must be uniformly bounded, or tend
to zero if such a stronger conclusion is wanted.

## L2. The variational value and the unique selected mean label

At each `(t,z)`, define

    Gamma_(kappa,i)(t,z)
      =inf_(mu probability, integral a dmu=z)
          {integral [q(t,a)+F(t,a)]dmu(a)
                  +(kappa/2)[integral ell(t,a)dmu(a)-i]^2},
    K=Gamma_(kappa,i)-q.                               (L3)

The infimum is attained by genuine finite original-phase atoms. The
selected mean label

    b(t,z)=integral ell(t,a)dmu(a)                      (L4)

is the SAME for every optimal measure. It is continuous in `(t,z)`.
The optimal probability measure itself need not be unique. One may choose
an optimal measure with at most `N=2d+2` atoms.

The value is convex in the whole phase, and

    0<=K(t,z)<=F(t,z)+(kappa/2)[ell(t,z)-i]^2,
    K=integral F dmu
       +[integral q dmu-q(z)]+(kappa/2)(b-i)^2.         (L5)

Every term on the last line is nonnegative. In particular

    (kappa/2)|b-i|^2<=K.                               (L6)

For an optimal array `(theta_l,a_l)`, put

    eta=kappa(b-i).

Every positive atom is a contact of the effective original obstacle

    q+F+eta ell                                         (L7)

with one common supporting phase normal. In (L7), eta is a scalar fixed
at this particular source/optimal measure. It is not differentiated
through a chosen optimizer. Since i is a binary endpoint,

    eta[ell(a)-i]>=0 for every a.                       (L8)

This sign will be useful in a uniform native contact-localization step.

### Attainment and cardinality without an escaping atom

Here are details specific to the linear-minus-logarithmic q. Write
`g=q+F` and define the convex normal value

    Psi(p)=sup_(mu probability)
        {integral [p dot a-g(a)]dmu
                           -(kappa/2)(integral ell dmu-i)^2}.

It lies between `g^*(p)-kappa/2` and `g^*(p)`. Its effective domain is
therefore the same OPEN ellipsoid as in OAC. At an interior p, the
quantity `g(a)-p dot a` tends to infinity linearly. The penalty changes
by at most kappa times the mass moved when a portion of a measure is
replaced by one fixed reference point. Thus an optimizer for Psi never
needs points where `g-p dot a` exceeds its reference value by more than
kappa. All optimizers are supported on one compact set, uniformly on
local interior normal patches.

The set of maximizing measures for Psi is compact and convex. Strict
concavity of the negative quadratic penalty forces their mean labels
to agree. The directional derivative of Psi is the maximum of their
phase means against the direction. Consequently every subgradient of
Psi is itself the phase mean of a maximizing measure. The closed
convex conjugate `Psi^*` is finite, with lower bound q and upper bound
`g+kappa(ell-i)^2/2`. Its supporting normals have finite Psi and hence
belong to the open domain. The preceding subgradient description then
gives an optimizer with its prescribed mean z. This proves that the
literal infimum in (L3) equals `Psi^*` and is attained.

Strict convexity of the penalty in b also proves directly that two
primal optimizers with different mean labels cannot both minimize:
their mixture would have a smaller value. First variation toward a
point mass in the unconstrained dual problem yields (L7). On its
contact set, `g` is an affine combination of phase and ell. Preserving
the moments `(a,ell(a))` therefore preserves the cost. Removing affine
dependences in this `2d+1` dimensional moment vector gives at most
`2d+2` atoms. Zero-weight slots may be padded by other contact points.

The same open-domain argument and bounds yield a locally compact closed
optimal-array graph at each fixed kappa/stage. The value and selected b
are continuous by compactness and uniqueness of b. The phase normal is
unique because, at any positive atom, it equals the gradient of the
same smooth effective obstacle (L7); eta is already unique. Thus the
value is C1 in phase. Translating all atoms vertically and using the
finite velocity bounds of F and ell proves its global C1,1 velocity
bound. The constant may depend on kappa and the finite stage. This is
sufficient for the annulus passage; it is not a native uniform Hessian
claim.

## L3. Exact kinetic derivative and one-atom source identity

Along a free flight, transport a FIXED optimal measure with the phase
flow. Its mean follows the center; `Dq=0`. Differentiating its cost and
using the two-sided touching argument at a free-flow differentiation
point gives, for every optimal array,

    D_flow K=sum_l theta_l[D F+eta D ell](t,a_l).        (L9)

No derivative of b, the weights, or the contact locations is inserted.

Move only atom l by `(0,w)` and let `u=theta_l w`. The candidate mean
label is

    b_cand=b+d_l,       d_l=theta_l Delta_w ell(a_l).

Let `G_l>=0` be the literal gap between that candidate's FULL cost in
(L3) and the new optimal value at center `z+(0,u)`. The exact identity
is

    Delta_u K
      =theta_l Delta_w(F+eta ell)(a_l)
        +theta_l Delta_w q(a_l)-Delta_u q(z)
        +(kappa/2)theta_l^2 |Delta_w ell(a_l)|^2-G_l.   (L10)

In particular the regularizer is not discarded at the receiving point.
Its exact quadratic remainder is displayed.

The pulled center row is still

    k_hat(u)=sum_(theta_l>0)theta_l^sigma
                                      k(t,a_l,u/theta_l),

with OAC's structural bounds using the new `N=2d+2`. Combining (L9)
and (L10), pairing the original even rows, and applying (L1), gives

    D_flow K+L_(k_hat)K
      <=A+kappa a
        -[1-(3/2)kappa epsilon]sum_l theta_l B(t,a_l)
        +P_q-sum_l integral G_l k_l nu.                (L11)

Indeed `|eta|<=kappa`, and the quadratic jump remainder is at most
`(kappa epsilon/2)sum theta_l^2 B(a_l)`; use
`theta_l^2<=theta_l`. Under (L2) the retained coefficient is at least
one half. The native small parameter is used only in these displayed
absorption steps, not to suppress the contact-switch term by fiat.

The combined full-tail penalty P_q is exactly the expression in OAC.
Equation (L5) again gives `integral q dmu-q(z)<=K`; hence on a fixed
center compact U,

    P_q<=C_U c[1+log(1+K/c)].                           (L12)

This constant is independent of kappa and the global bound M. The full
q operators are not separately integrated at low stable order.

## L4. Actual center law and a uniform source ledger

Construct the continuous compatible row from `delta_w^2 K` exactly as
in OAC (O6), using the bounds for `N=2d+2` and a fixed row smoothing
margin. Define the continuous-array cost

    C_mu=(1/2)sum_l theta_l B(t,a_l)
                         +lambda sum_l integral G_l nu,
    ell_cost(t,z)=min_(mu optimal) C_mu.                (L13)

The optimum b, and hence eta, is unique at each center. The gap and
cost are continuous on local optimal-array compacts; the minimum is
nonnegative and lower semicontinuous. The same compact measurable
selection as OAC chooses one actual minimizing array.

The finite-annulus construction gives a genuine full stable center law.
At cutoff r the original omitted mark region is `|w|<=r/theta_l`.
Apply OAC's estimate (O27) to the fixed-stage field `F+eta ell`, with
`|eta|<=kappa`. Its error is `C_(stage,kappa) r^min(1,2-sigma)` and
vanishes before taking a native or kappa limit. The extra positive
quadratic label jump term is bounded by the FULL original energy in
(L1), so no estimate of a deleted original tail is needed for it.
For the nonnegative gaps retain a fixed center mark threshold before
the weak-law passage, then use monotone convergence as in OAC.

Thus, at every bounded honest stop tau whose sending centers lie in U,

    E K(tau,Z_tau)
      +E integral_0^tau [ell_cost+(lambda_*/4)A_K]dt
    <=E K(0,Z_0)
      +E integral_0^tau [A+kappa a+C_row
                 +C_U c(1+log(1+K/c))]dt.              (L14)

The actual jump-exit value is retained. The global cutoff argument of
OAC supplies a conditional supermartingale and optional stopping;
its auxiliary outside bound may depend on the fixed stage and kappa,
but disappears from (L14). The compatible row is an explicitly new
row, not the original rough pulled mixture. Its ellipticity constants
are independent of kappa, epsilon, and the original stage.

Let

    B_0=E K(0,Z_0),
    C_*=C_(U,T)[B_0+(A+kappa a+C_row+c)T].              (L15)

Gronwall, using `c log(1+r/c)<=r`, bounds both the expected stopped
height and the retained integrated contact cost by a structural
multiple of C_*. In particular these bounds are uniform in kappa if
`B_0` and `kappa a` are uniform.

There are two honest initialization mechanisms:

* At an actual pure starting point with `ell=i`, the point-mass
  competitor gives `K<=F`, so the penalty contributes ZERO initial
  height.
* More generally, a prescribed initial center law may have an explicit
  pure-i mean representation of bounded `integral(q+F)-q(center)`.
  That representation also pays zero penalty. It gives a bound B_0
  without asserting the original field's value at the center.

The second mechanism is relevant to inherited positive-age native
envelope witnesses. These two mechanisms must not be conflated.

## L5. Strong convexity pays the actual selection term

Fix a receiving center. Let `mu_*` be an optimizer there and let
`mu'` be any other probability measure with that SAME phase mean.
The linear portion of the cost is affine under mixing, while the
quadratic portion gives

    J((1-s)mu_*+s mu')
      =(1-s)J(mu_*)+sJ(mu')
        -(kappa/2)s(1-s)[b(mu')-b(mu_*)]^2.

Optimality and division by s, followed by `s down to 0`, imply

    J(mu')-J(mu_*)>=(kappa/2)[b(mu')-b(mu_*)]^2.        (L16)

Apply this to the literal one-atom candidate in (L10). Its reselection
term is

    S_l=b(t,z+(0,theta_l w))-b_cand.

The exact receiving gap therefore satisfies

    G_l>=(kappa/2)|S_l|^2.                             (L17)

This is precisely the term left unbounded in OLS. It is now paid by
strong convexity of the added mean-label penalty, not by an invalid
identification with an original pointwise label increment.

Mark each actual center jump by the same original-atom conditional
probabilities as OAC (O32). Positive compensation gives

    E sum_(s<=tau) G_selected<=C C_*,
    E sum_(s<=tau)|S_selected|^2<=C C_*/kappa.          (L18)

The literal candidate increments use the ORIGINAL full label energy:

    E sum_(s<=tau)|d_selected|^2
       <=C epsilon E integral_0^tau sum_l theta_l B(a_l)dt
       <=C epsilon C_*.                               (L19)

Because b is a uniquely defined continuous state function, its actual
pre-/post-jump difference is unambiguous and equals `d_selected+S_selected`.
Consequently

    E sum_(s<=tau)|b(s,Z_s)-b(s,Z_(s-))|^2
                         <=C(epsilon+1/kappa) C_*.     (L20)

All jumps, including the true jump exit, are included. A candidate
receiver with a tiny atom weight is not assigned an individual height
bound. Its full objective, including the actual squared label penalty,
is retained in the gap.

## L6. Uniform label retention and the exact native order

Equation (L6) and (L14) immediately give

    E |b(t wedge tau,Z_(t wedge tau))-i|^2<=2C_*/kappa.  (L21)

There is also a uniform-in-time probability statement. The stopped
source inequality is bounded above by `C K+A+kappa a+C_row+C_U c`.
The usual exponential integrating factor and addition of the constant
source allowance make a nonnegative supermartingale. Its maximal
inequality, combined with (L6), yields for each `r>0`

    P(sup_(t<=T)|b(t wedge tau,Z_(t wedge tau))-i|>r)
                           <=C C_*/(kappa r^2).         (L22)

No temporal derivative or BV of an arbitrary contact selector was
used. The squared jump ledger (L20) is not a claim of small total
continuous variation of b; (L22) instead follows from the nonnegative
height penalty itself.

In a legitimate native instantiation with `epsilon=C alpha` and
`a=O(alpha)+o_j(1)`, first choose the finite kappa and all contact/source
domains. Send the classical index j to its prescribed limit. Then one
may take a diagonal with

    kappa -> infinity,       kappa alpha ->0,
    kappa o_j(1) ->0.                                   (L23)

The retained source allowance is uniform, the actual jump work in
(L20) tends to zero, and (L22) keeps the selected mean near its target
label. The full original-row source/label coupling in (L1) is the
reason this large penalty can be afforded. It would not be legitimate
to insert an arbitrary feature with an O(1) source multiplied by kappa.

## L7. What is still required for communication

The constructed phase center is a barycenter, not a genuine original
phase contact. The two choices `i=0,1` yield different variational
potentials, potentially different continuous rows, and different
actual laws. Even if their center laws overlap, their original-phase
representations may carry different pure colours. Thus (L20)--(L22)
do not by themselves contradict native separation.

The theorem supplies a precise source-paid solution to the previous
reselection-energy obligation. A closing argument still needs actual
phase/receiving fidelity tying the center to its genuine original
atoms, a source-preserving common-current comparison, or another use
of the original equation away from the resulting contact sets. The
native globalization and initial witness requirements remain explicit
until separately proved.
