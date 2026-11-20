# Original-mass background entropy: a coercive rectangle and its exact fine-face debt

Date: 19 November 2026 UTC. Author: `/root/regularisation_challenge`.

Status: new auxiliary physical/regularization ledger and an explicit
all-prior error-budget obstruction. Independent audit requested. The
physical test acts on the ORIGINAL observed mass. It therefore has no
Bessel transport commutator. Its remaining coefficient and relative-score
errors have the auxiliary powers recorded below; those powers do not
presently yield a physical fine-face estimate.

Exact inputs reconstructed:

- `challenge_all_order_bessel_matrix_potential.md`,
  `8a6002d80add612cf5c4febb6b79dec46162d6fd`, with audit
  `a319d3bd35b0793938c81705f1a14926747a9179`;
- `duality_kinetic_cauchy_reverse_carrier_budget.md`,
  `4a9168ad1eb25196cc028315b507eab448b079a3` (KC), independently audited
  in `../audits/challenge_audit_kinetic_cauchy_reverse_carrier.md`,
  `4078b05850304751302387eb58609d5b50a1f765`;
- `root_subscale_kinetic_cauchy_entropy_payment.md` (K), whose full
  translation-entropy split and adverse-sign payment were reconstructed
  while deriving the formulas below;
- the earlier correct-carrier matrix integration by parts in
  `challenge_bessel_shift_entropy_flux_coercivity.md`,
  `17c91d6757853117d5e2172c1a5c98baca459756`, audited at
  `14a388026adaf092c727cce19af2234ab1682278`.

## 1. Exact original equation and choice of regularizer

Write

    p=2/sigma>1, b=1-sigma/2, k=p-1=pb>0.

Fix a Bessel parameter m>0. The exact finite-matrix representation is

    T mu=c_m D_v D_v:(A J_m mu)+S_m,
    T=partial_t+v.grad_x,
    lambda0 Id<=A<=Lambda0 Id,
    c_m=Z_m/2=C_(d,sigma)m^(-b).                            (R1)

S_m retains the original finite sources, true exits and the finite signed
remainder. The physical derivation below is first made for smooth compact
positive populations. It also applies to compact alive original
populations with their finite signed source measure, by the usual compact
test/positive convolution passage. Pure auxiliary estimates below require
only a finite positive prior, with no moment assumption.

Let R>=1 be a fixed Gaussian spatial stretch, to be chosen structurally.
Use

    Q_R(h)=[[2R^2 h^(p+2),-R h^(p+1)],
            [-R h^(p+1),h^p]] tensor Id,
    B_R=Q_R'/2,
    S_h=G_(Q_R(h))*K_h,
    Khat_h=exp[-int_0^h s^(a-1)|eta+s xi|ds],
    a>=1, a>1/sigma.                                      (R2)

Both Q_R and B_R are positive definite. The Cauchy core is strictly
smaller than the natural Gaussian core. Its positive auxiliary generator
and physical commutator are kept, not deleted.

Set, at each physical time,

    f=S_h mu, g=J_m f,
    A_h g=S_h(A J_m mu),
    r_f=1+f, r_g=1+g,
    ell_f=log r_f, ell_g=log r_g,
    H_f=int [(1+f)log(1+f)-f].                             (R3)

The physical coefficient m is fixed as h varies. The matrix numerator
and g are therefore a common positive auxiliary pair.

## 2. Background reverse entropy is a moment-free auxiliary resource

Define the finite generalized relative entropy

    D_+(h)=int [r_g log(r_g/r_f)-r_g+r_f].                   (R4)

The pointwise log-sum inequality for the identical unit background gives
`0<=D_+<=D(g||f)`. KC therefore proves

    D_+(h)<=M[C+N log(1+A_m h^(-a))],
    N=2d+2, A_m=sqrt(db/m), M=mu(phase).                    (R5)

Both backgrounds solve the SAME Gaussian plus Cauchy auxiliary equation,
since both generators annihilate constants. Its generalized entropy
identity has nonnegative Gaussian dissipation

    E_B(h)=int r_g |grad ell_f-grad ell_g|_(B_R)^2.

The symmetric Cauchy perspective dissipation is also nonnegative. On a
positive h interval the backgrounds are bounded above and below, and the
finite generalized entropy permits the cutoff argument used in the
shift-entropy audit. Thus KC's integration by parts gives, for every
theta>0,

    int_0^H h^theta E_B(h)dh
       <=M H^theta[C+N log(1+A_m H^(-a))+Na/theta].          (R6)

This pays the carrier r_g directly. There is no change from an f-carrier
estimate. In particular, with

    E_v=int r_g |grad_v ell_f-grad_v ell_g|^2,

the metric comparison for B_R gives

    int_0^H h^(k+theta)E_v dh
       <=C_p M H^theta[1+log(1+A_m H^(-a))+a/theta].        (R7)

For the passive matrix label, the quadratic perspective identity under
the SAME Gaussian plus positive Cauchy flow gives

    -partial_h int g |A_h|_F^2
       >=2 int g |grad A_h|_(B_R)^2.

The omitted Cauchy label dissipation is nonnegative. Consequently, for

    L_v=int g |grad_v A_h|_F^2,

one has

    int_0^H h^k L_v dh<=C_(p,d,Lambda0)M.                  (R8)

These are the exact available auxiliary powers. R7 is not an unweighted
physical-error bound.

## 3. Original-mass physical flux: no Bessel commutator

Because f observes mu itself, its exact physical equation is

    T f=c_m D_vD_v:(A_h g)+C_R^G f+C_h^C f+S_h S_m,
    C_R^G=R h^(p+1)Delta_x-h^p D_x.D_v.                    (R9)

The Bessel observation appears in the flux carrier g only. No equation
for g is substituted into R9. In particular there is NO term
`-(b/m)D_x.D_v P_m g` in this equation.

Test by ell_f. Write `e_v=grad_v ell_f-grad_v ell_g`. The matrix work is

    P_f=c_m int A_h g:D_vD_v ell_f
       =-c_m int [A_h grad_v g+g div_v A_h].grad_v ell_f.

Since `grad_v g=r_g grad_v ell_g`, the same three Young inequalities as
in the earlier shift-flux proof give

    P_f<=-(c_m lambda0/2)I_gv+C c_m(L_v+E_v),
    I_gv=int |grad_v g|^2/(1+g).                           (R10)

The coefficient-gradient cross uses `g^2/(1+g)<=g`; the relative-score
cross uses exactly r_g. Thus R10 is legitimate under the new resource
R7, although the latter has a nontrivial auxiliary weight.

The signed-source test is simply `S_h^*ell_f`. Since convolution by K_h
does not increase the Gaussian supremum,

    ||S_h^*ell_f||_infinity
       <=log(1+C R^(-d)M h^(-d(p+1)))
       <=C_(M0,R,d,p)[1+|log h|]                         (R11)

when M<=M0 and h<=1. Finite total-variation physical sources are therefore
integrable in h. Unlike the reverse entropy's physical variation, this
test contains no g/f ratio.

## 4. A tuned negative auxiliary direction has a coercive spatial block

Choose

    kappa=1/[2(p+2)R].                                    (R12)

The physical-minus-auxiliary Gaussian matrix is

    Cmat_R^G-kappa B_R
      =[[ (R/2)h^(p+1), -(p+3)h^p/[4(p+2)] ],
        [ -(p+3)h^p/[4(p+2)], -p h^k/[4(p+2)R] ]]
                                                        tensor Id.

Completing its square gives, with `I_fx=int r_f|grad_x ell_f|^2` and
`I_fv=int r_f|grad_v ell_f|^2`,

    -int r_f |grad ell_f|_(Cmat_R^G-kappa B_R)^2
       <=-(R/4)h^(p+1)I_fx+(C_p/R)h^k I_fv.               (R13)

The notation on the left denotes the signed quadratic form, not a norm
of an indefinite matrix.

The Bessel mass comparison is also exact. The conditional Gaussian
velocity covariance of Q_R, given its x component, is `h^p Id/2`,
independent of R. Adding a velocity Gaussian variance q<=h^p/2 lowers
the Gaussian density by at most the factor `2^(-d/2)`. Integrating the
Gamma mixture over those q gives, for sufficiently small fixed H,

    g>=c_* h^k f, r_g>=c_* h^k r_f,
    c_*=c_(d,b)m^b, 0<h<=H,
    c_* h^k<=1.                                         (R14)

Here `mH^p` is bounded by a fixed constant. The product `c_m c_*` is
structural and independent of m. It follows that

    h^k I_fv<=2c_*^(-1)(I_gv+E_v).                        (R15)

Choose R sufficiently large, depending only on the fixed structural
tuple, so that the I_gv debt from R13--R15 is absorbed into R10.
No coefficient contrast is assumed small.

## 5. Complete differential inequality and all source charges

The single-density Cauchy charge in this negative auxiliary direction is
paid absolutely by K's translation-entropy split. More explicitly, for
any slope |s|<=Ch, Gaussian translation gives entropy cost
`CM|w|^2/h^p`, while KC gives `CM[1+log(1+C|w|/h^a)]`. Splitting the
order-one Levy integral at `|w|=h^(1/sigma)` yields

    D_(L_s)^eta(f)<=CM h^(-1/sigma)(1+|log h|).

The total variation of the scalar weights in `C_h^C-kappa A_h^C` is at
most a constant times `h^(a-1)`. Hence its absolute entropy charge is

    C M h^(a-1-1/sigma)(1+|log h|),                       (R16)

integrable because a>1/sigma. This retains the adverse sign rather than
declaring a negative auxiliary generator Markovian.

Combining R9--R16 proves the source-compatible coercive inequality

    (partial_t-kappa partial_h)H_f
       +c_1 c_m I_gv+c_2 R h^(p+1)I_fx
       <=C c_m(L_v+E_v)
          +CM h^(a-1-1/sigma)(1+|log h|)
          +<S_m,S_h^*ell_f>.                             (R17)

All positive constants here depend only on the declared parameters.
For compact alive populations the physical transport integration can
also be justified after smoothing despite the Cauchy noise's infinite
first moment: use cutoffs with velocity radius R_cut and position radius
R_cut^2. The transport cutoff error is bounded by `C H_f/R_cut`; the
finite generalized entropy and the fixed-positive-h derivative bounds
pay the remaining boundary terms. No first moment of the artificial
Cauchy noise is assumed.

R17 is an actual physical/auxiliary inequality. The problem is now its
unweighted right side, not an omitted Bessel transport term.

## 6. What the available rectangle can and cannot give

Let omega=k+theta, theta>0. Multiply R17 by `w(h)=h^omega` and integrate
over a physical interval [t0,t1] and `h0<=h<=H`. The derivative terms are

    int w[H_f(t1,h)-H_f(t0,h)]dh
       -kappa int_[t0,t1] [w H_f]_(h0)^H dt
       +kappa int_[t0,t1] int_(h0)^H w' H_f dhdt.           (R18)

In particular the fine face has the FAVORABLE sign

    +kappa h0^omega int_[t0,t1] H_f(t,h0)dt.                (R19)

R7--R8 pay the weighted matrix errors, R16 pays its weighted Cauchy
charge, and R11 pays every finite signed source. Initial-physical-time
and coarse-h entropy faces are finite from
`H_f<=M log(1+||f||_infinity)`. Thus R18 gives a genuine uniform bound
on the weighted fine face, the w' entropy term, and the displayed
weighted Fisher terms.

It does NOT bound the unweighted fine entropy. Since omega>0,
`h0^omega` tends to zero. Dividing the resulting estimate by that factor
would reintroduce an unbounded inverse power. A local source with finite
total variation does not cure this loss.

The spatial Fisher scaling also shows why this is not yet a new
unsmoothing estimate. Gaussian-score Jensen alone gives, for EVERY
finite prior,

    I_fx<=C M/(R^2 h^(p+2)),
    I_gv<=C M/h^p.

Consequently

    int_0^H h^omega h^(p+1)I_fx dh<=CM H^omega/(R^2 omega),
    int_0^H h^omega I_gv dh<=CM H^theta/theta.               (R20)

Both finite weighted quantities already exist for an arbitrary prior.
The currently payable rectangle therefore does not distinguish a
singular original spatial marginal from a regular one.

Choosing a Gaussian exponent p larger than 2/sigma does not fix this
certificate. The adverse velocity block has scale h^(p-1), while the
Bessel comparison has scale h^(pb). Absorption requires
`p-1>=pb`, or `p>=2/sigma`; the natural exponent is the smallest allowed
one. Increasing it weakens the auxiliary velocity metric further.

## 7. Explicit divergence of the unweighted reverse-score error

There is a direct all-prior obstruction to simply dropping the auxiliary
power from E_v. Take the FIXED point prior `mu=delta_(0,0)`, with the
Gaussian covariance R2 and any strictly subscale Cauchy choice
`a>1/sigma`. Let alpha=2b=2-sigma and epsilon=h^(1/sigma).
In the natural coordinates `(x,v)=(h epsilon y,epsilon u)`, the Cauchy
noise has size `h^(a-1/sigma)` times one fixed phase probability law.
It therefore tends to zero, while the Gaussian covariance is fixed.
The rescaled f and its first derivatives converge locally uniformly to
that positive Gaussian.

The Gamma formula for the Bessel kernel gives its three origin regimes:
`|v|^(alpha-d)` if alpha<d, `log(1/|v|)` if alpha=d, and a finite positive
value if alpha>d. After convolution with the fixed Gaussian, the
rescaled g, divided respectively by

    t_epsilon=epsilon^alpha,                 alpha<d;
              epsilon^d log(1/epsilon),      alpha=d;
              epsilon^d,                    alpha>d,          (R21)

converges locally uniformly with its velocity derivative to a positive
profile. In the first case it is the velocity Riesz potential of the
Gaussian; in the other cases its conditional velocity profile is
constant. This convergence survives the vanishing Cauchy convolution:
the Gaussian-convolved normalized Bessel profiles and their first
derivatives are uniformly bounded, and the Cauchy convolutions form an
approximate identity.

The limiting velocity logarithmic gradients of f and normalized g are
different on a fixed compact set. For alpha<d, a Riesz potential of a
Gaussian is not a constant multiple of that Gaussian; for alpha>=d the
second profile is constant in the conditional velocity coordinate.
Both original physical densities tend to infinity on this compact set
after the phase Jacobian is restored, so adding the unit background
does not change the limiting logarithmic gradients there. It follows
that, for all sufficiently small h,

    E_v(h)>=c t_epsilon epsilon^(-2).                    (R22)

Thus the explicit lower bounds are

    E_v(h)>=c h^(-1),                    alpha<d;
    E_v(h)>=c h^(-1)log(1/h),             d=1, sigma=1;
    E_v(h)>=c h^(-1/sigma),               d=1, sigma<1.   (R23)

These exhaust the dimensional regimes because 0<alpha<2 and d>=1.
In every case `int_0^H E_v(h)dh=infinity`. This example already permits
a constant physical matrix label, so the divergence does not originate
in the coefficient-gradient term.

This is an auxiliary charge obstruction for one finite prior. It is
NOT an actual evolving solution of R1 and does not refute a stronger
physical-time estimate. Nor does it prove that k+theta is the optimal
possible weight. Its precise use is to rule out charging the unweighted
error in R17 by a uniform all-prior bound of the type currently available.

## 8. The next mathematical obligation

The new Cauchy observer and the original-mass test remove two genuine
defects: the old reverse-carrier substitution and the Bessel transport
commutator in this particular physical equation. The tuned Gaussian
matrix then gives a coercive spatial sector with a logarithmically
bounded original source test. What remains is a physical-time mechanism
that pays the UNWEIGHTED L_v+E_v error, or a different functional whose
fine face controls the original spatial marginal while discarding the
unnecessary fine velocity entropy.

A positive auxiliary weight alone does neither, as R18--R23 show.
Retaining signed current structure, an appropriate conditional entropy,
or an exact clock-based local theorem are possible next interfaces.
No phase absolute continuity claim or generic counterexample to the
target is inferred from this ledger.
