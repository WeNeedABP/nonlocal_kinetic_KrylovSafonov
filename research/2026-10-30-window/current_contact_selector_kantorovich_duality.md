# Exact finite-mark contact algebra for the complementary extremal rows

Date: 2026-10-30. Author: /root/sharp_current.
Status: complete finite-dimensional theorem, author reconstructed; independent
audit requested. This is a restriction on a proposed contact-only improvement,
not a counterexample to the ancient sharp-family hypothesis or to the target.

Dependencies: SSN `current_saturated_selector_narrow_caps.md`, frozen
bf8d3eeedd4af68b9520c275a3cb1a452ccefc33; NCF frozen
4590b4f1ea7698d90135d2d112aff62c77958577. All new assertions below are proved
in this note. No optimal-transport regularity theorem is invoked.

## CKD1. What the contact question really asks

At a high/low contact write p=D_w U_high and r=D_w U_low. A synchronous
shift which leaves a difference-only cost unchanged gives p-r<=0. The
hard complementary rows are

    q_high=m+a sign(p),       q_low=m-a sign(r),

with m=(lambda+Lambda)/2 and a=Lambda/2. Thus their difference is
`a[sign(p)+sign(r)]`, and the paired field-gap generator is

    (1/2) int {m(p-r)+a(|p|+|r|)} nu(dw).                 (CKD1.1)

The nonpositive synchronous difference alone does not control the positive
common-curvature term. In particular p=r>0 gives the two opposite extreme
rows. The question is whether ALL cross contact inequalities improve this.

For finite symmetric mark sets the answer is exact: optimizing over all
contact potentials and then using their canonical complementary rows gives
precisely the worst optimal-coupling value over arbitrary even marginal rows.
The canonical row has encoded the extremization, rather than removed it.

## CKD2. Finite mark space and the null-mark device

Let S be a finite subset of R^d\{0}, invariant under w->-w, and give it a
strictly positive symmetric measure nu. Put S0=S union {0}. Let

    c:S0 x S0 -> R,              c(0,0)=0.                 (CKD2.1)

For a difference cost Phi, the example is

    c(w_h,w_l)=Phi(Y,W+w_h-w_l)-Phi(Y,W).

No positivity of c is assumed. Let b=m-a>0 and B=m+a. Admissible rows
q_h,q_l are even functions on S taking values in [b,B]. A joint jump
coupling Q is a nonnegative measure on S0^2\{(0,0)} whose nonzero first
and second coordinate marginals are q_h nu and q_l nu, respectively.
Atoms on either coordinate axis are allowed. Define

    K(q_h,q_l)=min_Q sum c(w_h,w_l) Q(w_h,w_l).           (CKD2.2)

Every pair admits such a Q, for example the sum of its two axial measures.

Choose once and for all M>2B nu(S). If R_i=sum q_i nu, append null mass

    mu_i=q_i nu+(M-R_i) delta_0.

Every coupling pi of these equal-mass finite measures has

    pi(0,0)>=M-R_h-R_l>0.                              (CKD2.3)

Removing its (0,0) mass gives a Q as above. Conversely every Q extends
uniquely to such a pi by its required (0,0) mass. Indeed its off-origin
total mass is at most R_h+R_l<M. Because c(0,0)=0, the two minimizations
have the same value. This proves both existence and the asserted exact
meaning of the finite jump-coupling problem.

## CKD3. Finite Kantorovich duality with an EXACT contact at the source

Let C be the set of pairs of real functions u,l on S0 satisfying

    u(0)=l(0)=0,       u(w_h)-l(w_l)<=c(w_h,w_l)          (CKD3.1)

for every pair of marks. The ordinary finite linear-program dual gives

    K(q_h,q_l)=max_(u,l in C) sum_S (q_h u-q_l l)nu.     (CKD3.2)

For completeness, the usual dual initially allows arbitrary potentials
A,D with A(w_h)+D(w_l)<=c(w_h,w_l). Every primal minimizer has strictly
positive mass at (0,0), by CKD2.3. Complementary slackness therefore gives
A(0)+D(0)=0 for a dual maximizer. Replacing

    u=A-A(0),            l=-D-A(0)

preserves both feasibility and the objective, since both marginals have
mass M, and yields u(0)=l(0)=0. This is why a source CONTACT, rather than
only a subcontact inequality, costs nothing in this finite duality.

All mu_i entries are strictly positive. An optimal dual can therefore be
chosen with both finite c-transform equalities. If |c|<=C0, those
equalities imply osc(u),osc(l)<=2C0, and the normalization at zero gives

    |u|,|l|<=2C0.                                      (CKD3.3)

For example u_i=min_j(c_ij+l_j) implies
u_i-u_k<=max_j(c_ij-c_kj)<=2C0, with the reverse bound obtained by
interchanging i,k. The same argument applies to l. No regularity of
the optimizing potentials is asserted.

## CKD4. The exact selector identity

For u(0)=l(0)=0 write

    D_w u=u(w)+u(-w),          D_w l=l(w)+l(-w).

Because the row and measure are even, the finite field-gap generator is

    J(q_h,q_l;u,l)
       =(1/2) sum_S [q_h D_w u-q_l D_w l]nu(w).

For a fixed potential pair its maximum over the even row pair is attained
by the canonical complementary selectors

    q_h^u=m+a sign(D_w u),       q_l^l=m-a sign(D_w l).   (CKD4.1)

The value is

    F(u,l)=(1/2) sum_S {m(D_w u-D_w l)
                              +a(|D_w u|+|D_w l|)}nu(w).

Consequently the following equality is exact:

    max_(u,l in C) F(u,l)
       = max_(q_h,q_l even in [b,B]) K(q_h,q_l).         (CKD4.2)

Proof: insert CKD3.2 on the right, interchange the two SUPREMA (there is
no minimax interchange), and maximize each even row coordinate. Compactness
of the row cube and finite-LP continuity give an optimizing row pair; a
normalized bounded dual maximizer for that pair then also maximizes F.
Equivalently one can use sup throughout and then use CKD3.3 to get
attainment. This proves the claim without asserting that an arbitrary
preselected pair of potentials is optimal for an arbitrary row pair.

One may add any fixed transport contribution to both sides. To identify it
with the field transport requires a differentiable genuine contact; that
additional regularity is NOT supplied by this finite construction.

## CKD5. Soft selectors lose only the known finite source allowance

Let delta(w)>0 be even, and let H=clip_[-1,1]. Replace the selectors by

    q_h=m+a H(D_w u/delta(w)),
    q_l=m-a H(D_w l/delta(w)).

Their objective F_delta satisfies, for EVERY admissible potential pair,

    0<=F-F_delta<=(a/4) sum_S delta(w)nu(w).              (CKD5.1)

Indeed for every real x,

    0<=|x|-xH(x/delta)<=delta/4.

There are two such errors and the paired generator has the factor 1/2.
Thus

    max_q K(q)-(a/4)sum delta nu
         <=max_C F_delta<=max_q K(q).                    (CKD5.2)

For the SSN field U=I+alpha times a first-order profile, its threshold
alpha eta(t)m0(w) corresponds to delta=eta(t)m0(w) here and its physical
objective is alpha F_delta. Replacing that threshold by
epsilon alpha eta m0 merely scales the NCF source constant by epsilon;
the cap proof is unchanged. Hence the soft loss can be arbitrarily small
in this contact diagnostic. This does not make the actual laws converge
uniformly as epsilon tends to zero.

## CKD6. Exact sharp-modulus realization of finite contact data

The dual potentials above are not just unrelated tag functions. For the
actual sharp same-time metric they can be values of ONE continuous field
with the two required same-velocity spatial anchors and exact modulus.

Choose x_h!=x_l and a common base velocity v, with
`|x_h-x_l|^(1/(1+sigma))=1`. Define

    rho(w_h,w_l)=1+|w_h-w_l|,
    c_alpha(w_h,w_l)=[rho(w_h,w_l)^alpha-1]/alpha.

For every sufficiently small alpha, take bounded normalized dual
maximizers u_alpha,l_alpha for CKD4.2 with this c_alpha. The potentials
are uniformly bounded as alpha tends to zero: the costs converge uniformly
on the finite set to log rho, and CKD3.3 applies with a common C0.
Prescribe on the finite two-plane set

    U_alpha(x_h,v+w)=1+alpha u_alpha(w),
    U_alpha(x_l,v+w)=  alpha l_alpha(w),      w in S0.     (CKD6.1)

These data obey the exact 1-Hölder condition for the metric d_k^alpha,
where d_k=|v-v'|+|x-x'|^(1/(1+sigma)). Indeed:

* The high-minus-low cross inequality is exactly the dual constraint.
* The reverse cross inequality is automatic for small alpha: its left
  side is -1+O(alpha)<0 and the allowed distance power is positive.
* Within either spatial plane, differences are O(alpha), uniformly over
  the finite set. Distinct marks have a positive minimum separation, and
  their distance powers tend to one. Thus those inequalities hold for
  every sufficiently small alpha as well.

The metric d_k^alpha satisfies the triangle inequality. Its elementary
McShane extension

    U_alpha(z)=min_j [U_alpha(z_j)+d_k(z,z_j)^alpha]

therefore extends all these values and has exactly the required modulus.
Clipping it to the minimum and maximum of the prescribed values preserves
the values and modulus. The resulting field is continuous and bounded,
has anchors U(x_l,v)=0 and U(x_h,v)=1, and has range contained in
[-C alpha,1+C alpha].

At these anchors the SSN selector is respectively +1 and -1. Its
canonical finite-mark rows are EXACTLY those from CKD5 for these two
dual potentials, with physical threshold alpha delta(w). The row is a
function of the single extended field, not an externally attached tag.
This confirms the relevance of the finite duality to the actual
common-field contact algebra.

This extension is not claimed to be C1 in space, to solve the original
equation, to have the ancient original martingale property, or to pay
the NCF global occupation budgets. It is an exact finite-contact
geometric test, not an actual sharp failure family.

## CKD7. First-order log cost and the precise remaining opportunity

Because c_alpha converges uniformly to log rho on the finite mark set,
and all its couplings have the same fixed total augmented mass M, their
optimal values, and then their maxima over the compact row cube,
converge to those for c_0=log rho. Thus the first-order contact problem
is literally the logarithmic finite Kantorovich problem, with the soft
source allowance in CKD5 as the only algebraic loss.

This result rules out an inference that the complementary-selector
formula and the full two-point contact inequalities alone automatically
improve the worst finite-row coupling estimate. They are its dual
optimization. It does NOT rule out using additional original-PDE
transport/time derivatives, ancient consistency, integrated curvature,
or a nonlocal-in-time contact construction to improve the actual family.

In particular the high-contrast Cauchy universal-cost obstruction in
`../2026-10-29-window/coupling_universal_row_cauchy_obstruction.md`
(c383fc3e4cc808379198b3e4709172b8da8f2571) is not silently transferred to
this theorem: its full-mark smooth projective cost, exact transport,
and ancient realization interfaces are additional obligations. CKD proves
the exact finite algebra requested before attempting that transfer.
