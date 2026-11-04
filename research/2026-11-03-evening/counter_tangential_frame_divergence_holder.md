# Tangential frame cancellation and an averaged-strain regularity criterion

Date: 4 November 2026. Author: `/root/counterexample`.
Status: complete proper-class candidate; independent reconstruction requested.
Abbreviation: TFD. The unrestricted target remains unresolved.

The moving-frame chain rule produces a TANGENTIAL quadratic velocity
field. Canceling every quadratic field, as in MVF, is stronger than
needed. Also only the symmetric part of the averaged linear drift
needs a bound. These two refinements give a threefold planar class
and a genuinely moving tetrahedral class in dimension three, with
constants controlled by divergence rather than the entire center
gradient.

## TFD1. General precise statement

Retain the exact original bounded classical solution, domains, stable
bounds, increment evenness, bounded essential source and exterior
conventions. Put sigma=2s and q=1+sigma. Let fixed orthogonal matrices
R_j and weights p_j>=0, sum p_j=1, satisfy

    sum_j p_j R_j=0,                                      (TFD1)

    sum_j p_j R_j^T Q(R_j w)=0 for every homogeneous
    quadratic vector map Q with w.Q(w)=0 for all w.        (TFD2)

Let b(t,x) and O(t,x) be C1, O orthogonal and |b|<=1/8. Suppose

    G(t,x,w)=f(t,x,b(t,x)+O(t,x)w)

is invariant under every R_j for |w|<7/8. Define the symmetric matrix

    S(t,x)=sum_j p_j R_j^T O^T sym(D_x b) O R_j.           (TFD3)

The additional quantitative assumption is ONLY ||S||<=L. In particular
there is no bound on b_t, O_t, D_x O, or the full norm of D_x b.

For structural beta>0 and C,

    ||f||_(C^(beta/q)(target))
      <=C(1+L)^(beta/sigma)(||f||_infinity+||h||_infinity).
                                                               (TFD4)

The exponent and the structural factor C depend only on d,s,lambda,
Lambda, independently of the symmetry collection. The exact identities
and averaged-strain bound are extra premises. They are not supplied by
the original kernel assumptions.

## TFD2. Why the actual quadratic field is tangential

Write D=D_x b and

    a=O^T(b_t+D b),
    Omega=O^T(O_t+b.D_x O),
    Omega_i=O^T partial_(x_i)O,
    A=O^T D O+Omega,
    Q(w)=sum_i (Ow)_i Omega_i w.

Orthogonality makes Omega and every Omega_i skew. Therefore

    w.Q(w)=sum_i (Ow)_i w^T Omega_i w=0.                  (TFD5)

This is the specific additional structure overlooked by an all-quadratic
cancellation requirement. No bound on Q is needed.

Holding physical velocity fixed in the chain rule gives exactly

    Tf(t,x,b+Ow)
      =G_t+(b+Ow).D_xG-[a+A w+Q(w)].D_wG.                (TFD6)

At the actual symmetry sources b+O R_jw, the fixed-frame gradient
identities are G_t(R_jw)=G_t(w), D_xG(R_jw)=D_xG(w), and
D_wG(R_jw)=R_j D_wG(w). Average TFD6. TFD1 removes the variable
transport and center acceleration, and TFD2 applies to Q by TFD5.
Consequently

    sum_j p_j Tf(t,x,b+O R_jw)
        =(partial_t+b.D_x)G-(Abar w).D_wG,
    Abar=sum_j p_j R_j^T A R_j,
    sym(Abar)=S.                                         (TFD7)

This is an exact equality before any absolute value. The unbounded
skew part, including the surviving temporal frame rotation, is allowed.

## TFD3. Complete analytic reduction and buffers

Use the radial velocity cutoff equal to one on B_(13/16), supported
in B_(7/8). It preserves every frame symmetry. At frame radius below
3/4, physical sources lie in B_(7/8). First discard the TRUE original
tail beyond physical mark radius 1/16, with cost C Lambda M. The
remaining inner extremals and original material derivative are locally
continuous, so their essential-source inequalities hold at all actual
symmetry sources. Restore the bounded cutoff tail afterward. This
does not require continuity of the original far exterior.

Orthogonal mark changes preserve the stable extremal class. Thus the
average in TFD7 lies in the same interval

    M^- Ghat-H_* <= (partial_t+b.D_x)G-(Abar w).D_wG
                                      <=M^+Ghat+H_*,
    H_*=H+C Lambda M.                                    (TFD8)

Follow x_s'=b(s,x_s) backward from a fixed final (t,x), and solve

    P_s'=-Abar(s,x_s)P_s,       P_t=Id,
    H0=min(1/16,log(51/50)/(1+L)).

The C1 coefficients give existence on the compact characteristic
strip. Their possibly large individual derivative bounds are used
only for existence. For each fixed y,

    (d/ds)|P_s y|^2=-2(P_s y)^T S(s,x_s)(P_s y).

The hypothesis ||S||<=L therefore gives ||P_s||,||P_s^(-1)||<=51/50.
It is the averaged strain S, not the full D_x b or full Abar, that
controls this estimate. The center trajectory moves by at most
|s-t|/8; no derivative of its spatial flow map is taken.

Set U(s,y)=Ghat(s,x_s,P_s y). Its ordinary time derivative is the
middle term in TFD8. The linear mark substitution has density
factor |det P_s||P_s z|^(-d-sigma). The fixed singular-value bound
therefore gives the same structural stable interval as MVF/RCG,
and evenness remains exact.

Every source margin remains unchanged:

    (51/50)(47/64)<3/4,
    |v|<=9/16 implies |O^T(v-b)|<=11/16<23/32.

The ordinary finite-cutoff parabolic estimate from VRH applies on
these fixed velocity balls. Rescaling it at
`r=min(1/512,(H0/2)^(1/sigma))` gives the physical velocity Holder
seminorm with constant C[(1+L)^(beta/sigma)M+H]. At the final time
P_t=Id and O(t,x) is an isometry. The inherited VM25/VSI interpolation
is then applied to the ORIGINAL equation for f, on the same enlarged
physical patch as RCG, yielding TFD4 on the exact target domain.
It does not differentiate a moving frame or center while comparing
two physical times.

## TFD4. Every balanced planar orthogonal collection cancels tangential Q

Let d=2 and J(x,y)=(-y,x). If Q=(Q_1,Q_2) is homogeneous quadratic
and x Q_1+y Q_2=0, setting y=0 and x=0 shows respectively that
Q_1 is divisible by y and Q_2 by x. Substitution then gives

    Q(w)=ell(w)Jw

for one linear form ell. For every orthogonal 2 by 2 matrix R,

    R^T J R=(det R)J,
    (det R)R=J R J^(-1).

Hence

    sum_j p_j R_j^T Q(R_jw)
      =Jw ell((sum_j p_j(det R_j)R_j)w)=0,

because the latter matrix sum is J(sum p_j R_j)J^(-1). Therefore
TFD2 is AUTOMATIC from TFD1 in dimension two. Reflections are
permitted in this calculation; no group closure is required.

For the three rotations through 0, 2pi/3 and 4pi/3 with equal weights,
conjugation kills every symmetric traceless 2 by 2 matrix. One can see
this directly by writing such a matrix as [[a,b],[b,-a]]: its two
coefficients rotate with angular frequency two, whose threefold
average is zero. Thus

    S=(div b)/2 Id.                                     (TFD9)

The complete estimate therefore holds under |div b|<=2L, with no
other center derivative bound. In particular, bounded C1
INCOMPRESSIBLE centers have L=0 even if their strain is arbitrarily
large. The theorem retains all original kernel freedom.

There is an important scope distinction. In dimension two,
conjugating this cyclic rotation group by an orthogonal O only
reverses its angles or leaves them unchanged. It is the SAME
physical group. The allowance of a moving planar cyclic frame is
therefore not, by itself, a new symmetry class beyond fixed-frame
BVS. The new planar conclusion here is the weaker divergence-only
center hypothesis and its structural constant. The corresponding
statement also applies to the fivefold example in MVF.

## TFD5. A genuinely moving tetrahedral example in dimension three

Let H be the twelve-element subgroup of SO(3) generated by

    D_1=diag(1,-1,-1),
    D_2=diag(-1,1,-1),
    C(x,y,z)=(y,z,x).

Equivalently H consists of D C^k, with k=0,1,2 and D one of the
four diagonal sign matrices of determinant one. This is a group:
the cyclic permutation normalizes those four diagonals. All its
matrices have determinant one, so it contains no minus identity.
Its four-diagonal average is zero, which proves its first moment
condition.

For any tangential quadratic Q, its uniform Reynolds average

    Qbar(w)=|H|^(-1) sum_(R in H) R^T Q(Rw)

is still tangential and is H-equivariant. The latter follows by
reindexing R S for any S in H. Equivariance under D_1 and D_2
forces its components to have the form

    Qbar(x,y,z)=(c_1 yz,c_2 xz,c_3 xy).

Indeed checking the six quadratic monomials against those two sign
characters leaves exactly the displayed monomial in each component.
Equivariance under C then forces c_1=c_2=c_3=c. Tangency says

    0=w.Qbar(w)=3c xyz

as a polynomial identity, so c=0. This proves TFD2 without an
incorrect assertion that every invariant third-order tensor vanishes.

For a matrix A, averaging R^T A R first over the four sign matrices
kills every off-diagonal entry; averaging over the cyclic permutations
equalizes the three diagonal entries. Therefore

    |H|^(-1) sum_(R in H) R^T A R=(tr A)/3 Id.

In particular S=(div b)/3 Id. The target estimate follows under
|div b|<=3L, independently of all frame derivatives and all other
center derivatives. Unlike the planar cyclic case, conjugating this
tetrahedral group by an arbitrary moving O generally changes its
physical symmetry axes. This is a genuinely moving-frame class,
still without central inversion.

## TFD6. Scope and dependencies

The new algebra is tangential rather than arbitrary quadratic
cancellation, and the new quantitative premise is bounded AVERAGED
strain. The planar divergence-only and tetrahedral examples verify
both conditions explicitly. These remain exact-symmetry proper
classes; they do not provide an approximate symmetry estimate or
an unrestricted original-law communication theorem.

The analytic inputs were independently reconstructed at these versions:

* MVF, `root_moving_velocity_frame_symmetry_holder.md`,
  `f8d40d09da8b99a9385b266c15641b782f132afc`, audited in
  `counter_audit_moving_velocity_frame.md`,
  `b5812e1b0cadb6ad2eec5879c7c03f4e38a556e0`;
* RCG, `root_reflection_center_graph_holder.md`,
  `b8c41cd05eab40f9d0088b3f62fd8ec48707d37d`, and its cited VRH
  ordinary proof, true-tail interface, and inherited VM25 interpolation.

The separate parent note `root_simplex_symmetry_one_sided_divergence.md`
investigates a still weaker, one-sided divergence hypothesis when the
averaged symmetric matrix is isotropic. Its audit is separate; that
refinement is not needed for any assertion proved here.
