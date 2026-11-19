# The posterior repair pays only original negative conflict curvature

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **NCR32**, version 1.
Status: exact scalar improvement and conditional SAME-HISTORY
source/current interface. A posterior-feedback law and a vanishing
native conflict-curvature estimate are not constructed here.

This continues PSD32 and QRP32, with the original native field and
its original PDE tangent retained. The new point is that redoing the
original comparison removes the envelope/fold receiving gap from the
adverse repair debit. The remaining quantity is original negative
curvature on one declared posterior-conflict set.

## 1. One original-contact scalar inequality

Let `a<=b`, `g=b-a>=0`, `lambda<=k<=Lambda`, and

    q_lo=lambda/2,   q_hi=Lambda+lambda/2.

Let C be a real posterior objective curvature. Define exactly

    q_rep=q_hi on {a<0,C>=0},
    q_rep=q_lo elsewhere.                              (NCR1)

Then

    q_rep a-k b
       <= Lambda b_- 1_(C<0)
              -(lambda/4)(|a|+|b|+g).                 (NCR2)

Proof. On `C<0`, NCR1 is the constant lower row, and LRS5 is
precisely the claimed estimate. On `C>=0`, NCR1 is the source-extremal
row for a. Thus

    q_rep a-k b=(q_rep-k)a-k g
                         <=-(lambda/2)|a|-lambda g.

Since `|b|<=|a|+g`, this dominates the negative term in NCR2.
The assertion includes `a=0` and `C=0` with the stated choices.

For a compatible envelope of a nonnegative original h, take

    a=delta_w^2 U(center),
    b=delta_w^2 h(original contact),
    g=G_w+G_-w=b-a.

The adverse term in NCR2 is ONLY `b_- 1_(C<0)`. In particular the
part of `a_-` produced by a large receiving gap g is not charged as
an adverse term. Comparing with the source-extremal envelope row and
then charging the entire excess `(Lambda/2)a_-` would hide this useful
cancellation. All three reserves in NCR2 hold simultaneously.

LRS6--7 give, at every such true contact,

    b_- <=2 min(A_Q |w|^2,h_contact)
         <=2 min(A_Q |w|^2,U),
    (Lambda/2) integral b_- 1_(C<0) nu
         <= K_Q U^(1-sigma/2).                        (NCR3)

This is a full-tail estimate. It is useful at fixed metric and small
physical time, but by itself loses the posterior-conflict restriction
and gives only the already explicit LRS metric/height debit.

## 2. The actual original native field, without a contact-label substitution

Use the fixed classical CPB stage W_j, its original pointwise
comparison row k_j^*, source residual `|g_j|<=h_j`, prescribed
immutable initial bit I, and honest original-domain exit tau_j.
Let

    H=min(W_j,1-W_j),
    s=+1 on W_j<=1/2,  s=-1 on W_j>1/2,
    a=delta_w^2 H,   b=s delta_w^2 W_j,
    g=b-a=R_fold>=0.                                  (NCR4)

Assume there is a genuine common kinetic law with row NCR1, where
the chosen C is a deterministic function of time, physical state and
mark obtained from that SAME law as specified in Section 4. It has
no immutable-tag argument. Its row remains between q_lo and q_hi.
No Markovization of a tagged occupation is made.

Before tau_j, the original PDE tangent is

    T W_j=g_j-L_(k_j^*) W_j.

The complete paired contribution to the folded drift is therefore
`q_rep a-k_j^* b`, not `q_rep a-q_rep b`. Applying NCR2 in the
concave Tanaka formula gives the actual stopped inequality

    E H(T wedge tau_j,Z_(T wedge tau_j))
      +(lambda/8) E integral_0^(T wedge tau_j)
                   integral (|delta^2 H|+|delta^2 W_j|+R_fold) nu dt
       <= E H(0,Z_0)+T h_j+D_conf,                   (NCR5)

where

    D_conf=(Lambda/2) E integral_0^(T wedge tau_j)
            integral (s delta_w^2 W_j)_- 1_(C(t,Z_(t-),w)<0)
                                                     nu(dw)dt. (NCR6)

The exit-causing jump and its true receiving W_j value are included.
The full original tail is never cut away. At a fold corner the usual
finite-annulus Tanaka passage retains its nonnegative concavity cost;
it does not assign a fictitious pointwise Hessian to H.

Let

    e_j=E|W_j(0,Z_0)-I|+E O_j+T h_j,
    O_j=sup_(t<=T) dist(W_j(t wedge tau_j,Z_(t wedge tau_j)),[0,1]).

Since `H>=-O_j`, NCR5 yields

    E integral_0^(T wedge tau_j)
       integral (|delta^2 H|+|delta^2 W_j|+R_fold) nu dt
                           <= (8/lambda)(e_j+D_conf). (NCR7)

The pointwise range envelope and stable upper-row maximal estimates
used in CPB7 apply to every actual law in this same bounded row
window. Hence at the prescribed fixed native strip

    e_j <= C_T D_alpha(T)+o_j(1),

with the original cutoff, birth and true-overshoot errors retained.
This statement does not transfer an old-law curvature expectation to
the new law: NCR7 is proved on the new law itself.

At each fixed classical j all original smooth curvature integrals
are finite. Uniform smallness of NCR6 is the NEW missing estimate,
not a consequence of this finiteness. The tautological bound of
NCR6 by a structural multiple of the total curvature in NCR7 has
an arbitrary ellipticity ratio and does not absorb it.

## 3. A first-moment clipped-label consequence

Set

    Y_t=W_j(t wedge tau_j,Z_(t wedge tau_j)),
    F_t=clip(Y_t) in [0,1].

The original PDE and NCR7 pay the actual raw finite-variation drift:

    E TV(B^Y;[0,T]) <= C(e_j+D_conf).                 (NCR8)

Indeed `|T W_j|<=h_j+(Lambda/2)A_W` and
`|L_(q_rep)W_j|<=q_hi A_W/2` before the true exit.

For clarity, only a first-moment curvature budget is needed for the
clipped label. Apply the two threshold Tanaka formulas to `Y_-`
and `(Y-1)_+`. Write their complete nonnegative predictable costs
as A_0 and A_1, including any nonnegative continuous Tanaka part.
After localization and then expectation,

    E A_0(T) <= E Y_T^- + E TV(B^Y),
    E A_1(T) <= E (Y_T-1)_+ + E TV(B^Y).              (NCR9)

The subtracted initial negative/positive parts are nonpositive and
were simply omitted. Since
`clip(Y)=Y+Y_--(Y-1)_+`, its predictable drift obeys

    E TV(B^F)<=3 E TV(B^Y)+E dist(Y_T,[0,1]).          (NCR10)

For fixed j, boundedness of Y and its localized smooth generator
justify the martingale expectations. The formulas retain all true
jumps. Under the kinetic jump law the resulting martingale is purely
discontinuous and the predictable finite-variation part is continuous,
as in the CPB/NBC convention.

The immutable bit I is measurable at birth. Since
`|F-I|=I+(1-2I)F`, the martingale part has zero mean even after
multiplication by `1-2I`. Consequently

    sup_(t<=T) E|F_t-I|
                    <=E|F_0-I|+E TV(B^F).            (NCR11)

The bounded-square identity and `|f^2-i|<=2|f-i|` then give

    E[M^F]_T <=4 E|F_0-I|+4 E TV(B^F).

Combining these estimates proves the complete actual native resource

    sup_t E|F_t-I|+E TV(B^F)+E[M^F]_T
                              <=C(e_j+D_conf).       (NCR12)

This is a conditional extension of CPB's already established clipped
resource to the repaired law. No original derivative is evaluated at
an independently copied receiver, and no new source law is inferred
merely from closeness of its paths to an old law.

## 4. One age-integrated current and one common row

Fix a finite observer-age interval and a declared nonnegative
integrable weight omega(h). Let its mass be `W_omega`. Use the
actual marginal pair `(mu_t,mu_t^F)` of the same repaired history,
including the honest stopped label. At every age define

    P_h=K_h*mu_t, Q_h=K_h*mu_t^F, u_h=Q_h/P_h,
    fbar_t=dmu_t^F/dmu_t,
    G_h=K_h*u_h, H_h=K_h*u_h^2,
    c_h(t,z,w)=delta_w^2 H_h(z)-2 fbar_t(z)delta_w^2 G_h(z),
    C(t,z,w)=integral omega(h)c_h(t,z,w)dh.            (NCR13)

The kernels are symmetric probability convolutions. At a fixed
positive age floor the usual fixed-stage full-integrability
requirements, or explicit annular limits, are retained. In particular
NCR13 is not a separate independent repair at every age.

PSD32's exact constant-row identity gives

    J_h(q)=(1/2)integral q c_h dmu_t dnu,
    J_h(1)=D_(0,h)
       =integral P_h(y)|u_h(y+(0,w))-u_h(y)|^2dy nu(dw).

Because NCR1 differs from q_lo only where C is nonnegative,

    integral omega(h)J_h(q_rep)dh
         >= q_lo integral omega(h)D_(0,h)dh.          (NCR14)

This is the full common-state coefficient current, including its
signed coefficient/label covariance. The actual fbar in NCR13 may
encode the stopped label's history; it is not replaced by a hidden
initial tag in the row.

For a transport-paid observer with a state-independent vertical
birth row `b_h(w)<=a_birth<q_lo`, subtracting that birth row in the
physical current leaves at least

    (q_lo-a_birth) integral omega(h)D_(0,h)dh.         (NCR15)

The own-observer positive dissipation stays in the exact observer
identity. The positive residual energy in NBC is bounded above by
`q_hi D_(0,h)`. Thus NBC's Young parameter can be chosen structurally
small enough to absorb its live jump cross term into NCR15. The
remaining integrated native payment is at most

                    C W_omega(e_j+D_conf).            (NCR16)

The actual rectangle's entrance, terminal, fine, exit and any spatial
cutoff faces remain exactly as in the underlying observer identity.
If the age weight or interval varies, its factor W_omega remains in
NCR16. No integrability of an infinite log-age weight is asserted.

## 5. The precise unresolved native interface

The following two statements would be substantive new inputs:

1. An actual common posterior-feedback law realizing NCR1, or a
   regularized version with explicitly vanishing source and current
   errors, using the same declared whole-age objective C.
2. A bound on the ORIGINAL negative conflict curvature NCR6 on that
   law, strong enough that `W_omega(e_j+D_conf)` vanishes in the
   required native/age limit, with the actual boundary faces retained.

The original receiving gap has already been retained positively in
NCR5. It cannot simply be charged again to pay the remaining defect.
QRP32's same-branch frozen example has `R_fold=0` and negative
original branch curvature on the conflict set. It therefore prevents
a purely pointwise payment by the crossing gap or live bracket alone.
It does not decide this full physical-history question.

For nonnegative true-contact envelopes, NCR3 supplies an explicit
fallback, but replacing the original center label F by repeatedly
reselected contact values would require its own drift, bracket and
gap theorem. NCR12 deliberately uses the original CPB field at the
actual center. The two interfaces are not silently identified.

No coefficient-only infinite-mark potential, new phase-density premise,
or generic one-field positivity estimate is used. The exact unrestricted
target remains unresolved.

## Exact sources read

- PSD32, `alternative_posterior_source_selector_exact_dual.md`,
  `8599bc4a6f86d340695f19c5cda88bb15166295b`.
- QRP32, `alternative_one_sided_posterior_repair_and_outer_row.md`,
  `97815c962604011ed49650d8ab61785eb162f45b`.
- LRS32, `receiving_constant_lower_row_contact_source.md`,
  `83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`, independently audited
  at `a65c0c3c9d87df9fcb88f97407fb570c4ab1df9a`.
- CPB v2,
  `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`; complete source reread.
- NBC32, `native_brier_current_and_source_absorption.md`,
  `7715d914075df2823ed03ce922c273fa4f9610ba`; complete source reread.
- QSD, `../../2026-11-15-continuation/notes/spatial_native_quadratic_sector_cancellation_and_uncolored_adjoint_gate.md`,
  `b2a3a73f191efa766fc21411a36ad74e2e478f8c`; complete source reread.
  Its native cancellation and remaining uncolored adjoint current are
  distinct from, and not claimed to be solved by, NCR6.
