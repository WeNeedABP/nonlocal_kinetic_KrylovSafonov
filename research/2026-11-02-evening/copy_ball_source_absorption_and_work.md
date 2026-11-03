# Positive ball-source absorption preserves the remaining whole work

Date: 2026-11-03. Author: /root/copy_current.
The original-threshold absorption and frozen-channel sign test were
suggested by /root. Status: auxiliary identity and diagnostic;
independent audit requested. This note retains all actual faces.

## BSA1. The extra source is the threshold derivative of a positive flux

Use BVT6's even uniform ball mark law

    Gamma(dw)=1_(|w|<B_0)dw/(2B_0),
    E_r(u)=L_Gamma(r-v)_+(u)>=0.

In fact the kernel is explicitly

    E_r(u)=(B_0-|r-u|)_+^2/(4B_0),
    partial_r E_r(u)=Gamma{u+w<r}-1_(u<r).          (BSA1)

Its total threshold mass is B_0^2/6. Let m(dt,dx,du) be the TRUE
positive extra-source departure measure. For GSC in the small-h
range q_h>=lambda_A it is

    m(dt,dx,du)=(q_h(t)-lambda_A)
                              Law_Q(X_t,V_(t-);t<tau)(dx,du)dt.

It is dominated by the actual forced-source premeasure. The finite
phase source is exactly

    Q_extra=(m *_v Gamma)-m.

This is the same GSC original-row equation, with its actual selected
left law, actual postsource future and actual terminal law. For a
genuinely killed population multiply by its PREDICTABLE pre-alive
flag, and retain its true post-death measure separately. An exit-
causing source mark is still included before its post-death face.

Define the nonnegative vertical source flux

    Z_extra(dt,dx,dr)=int E_r(u)m(dt,dx,du)dr.

Then, as an EXACT threshold distribution,

    Q_extra(v<r)dr=partial_r Z_extra.               (BSA2)

No nonlinear-readout compensator appears, because E_Gamma w=0.
BVT6 pays the original-U receiver error on this same Z_extra, with
the true forced postvalues, and its positive retained mass for small
h in the stated source/velocity-tail scope.

## BSA2. Absorb the source inside the same normal current

Fix |r|<L with L>B_0. Use RHF/MC's ORIGINAL-row current

    T_L=(rho_<r,j_<r,-Z_K),
    div T_L=[Q_extra(v<r)+Q_other(v<r)]dr.           (BSA3)

Here Q_other includes every actual remaining phase source and genuine
death face. The original small and large K marks remain. On the ball
channel RHF's subtraction is zero, since its removed mark sizes
exceed |u|+L>B_0.

Add the pure vertical current

    V_extra=(0,0,-Z_extra).

BSA2 gives the exact absorbed balance

    T_aug=T_L+V_extra
         =(rho_<r,j_<r,-Z_K-Z_extra),
    div T_aug=Q_other(v<r)dr.                       (BSA4)

Both vertical fluxes are nonnegative, so their direction remains
downward. Z_extra is finite, with finite threshold boundary by BSA1;
therefore this is an actual normal-current operation. It is the full
selected augmented-row flux represented in the original-row-plus-
source formulation, not a new law or a replacement future.

Pure vertical measure push through a specified base chart requires
no derivative of the forward base map: retain the physical source
marks and push the base measures jointly with the SAME observation.
At positive observation BSA4 is exact, and its finite vertical mass
and boundary pass to the same chart limit. The actual inverse marks
are those certified by MC, including completed source-time fibers;
no arbitrary value of a forward chart at an atom is assigned.

For a smooth threshold cutoff chi supported in (-L,L),

    div(chi T_aug)
       =chi Q_other(v<r)dr-chi'(r)(Z_K+Z_extra).      (BSA5)

All physical time/space localization terms and true initial,
terminal and death faces are retained as well. Absorption removes
Q_extra from the INTERIOR divergence, not from the complete balance.

## BSA3. Compact base-entropy work is EXACTLY unchanged

Every MC compact entropy potential c_eta depends only on the two
base chart coordinates y. Hence

    d c_eta . V_extra=0,
    d c_eta . T_aug=d c_eta . T_L.                  (BSA6)

This is also a distributional identity: differentiation of
c_eta(y)Z_extra(y,r) in r introduces no derivative of c_eta.
The Lipschitz base potential and the finite vertical current/boundary
give the same exact product rule. No receiving derivative is hidden
in this zero vertical pairing.

The boundary bookkeeping makes the cancellation transparent. Since
c_eta does not depend on r, BSA2 gives

    int c_eta chi(r) Q_extra(v<r)dr
                   =-int c_eta chi'(r) Z_extra.      (BSA7)

The former interior source term becomes the latter genuine threshold
face. Dropping that new face would falsely change the work. The
operation therefore cannot, by itself, make a nonzero signed
horizontal entropy work vanish or acquire a favorable sign.

## BSA4. An explicit frozen-position limit retains positive work

Use the ACTUAL restarted positive-floor source family of ABL, with
the same fixed finite ball Gamma in place of its annular example.
ABL's proofs use bounded source marks and deterministic finite rate;
no positive inner mark radius is needed. This diagnostic is a separate
stated source family from GSC's selected first-source law. It is not
an assertion of a new whole-graph stable process or a target
counterexample.

Write theta=(t-s)/h, source rate lambda_A, D(theta)=C-lambda_A e^theta,
M=C-lambda_A, and use ABL's limiting bounded-moment chart. Let

    a_bar(theta,x)=A-g_psi(theta,x)>1,
    x=g(y_2),       theta=Theta(y),
    r_0(y_2)dy_2=(x+M F_1(x))_#rho_s,
    u=u_s(g(y_2)).

For clarity the threshold below is the ORIGINAL velocity r, not the
arctan readout. RHF's original vertical flux has O(h) mass on fixed
threshold strips. MC13 bounds its horizontal pair term by the same
monotone pressure that vanishes in ABL11. ABL7 pays the local single
transport term. Thus ABL17--19 has the identical original-threshold
version

    J_r(y)=r_0(y_2)[D(Theta)1_(u<r)
                 +lambda_A(e^Theta-1)Gamma{w:u+w<r}],
    partial_1 J_r=w(y)[Gamma{u+w<r}-1_(u<r)],
    w(y)=lambda_A e^Theta r_0(y_2)/a_bar,
    partial_1 c_eta=g_eta(Theta,g(y_2))/a_bar.         (BSA8)

The added vertical source flux has the exact limit w(y)E_r(u)dy dr.
Consequently the ABSORBED limiting current is

    T_*= (J_r,0,-w E_r(u))dy dr,
    div T_*=partial_1 J_r-partial_r(w E_r(u))=0       (BSA9)

on the interior, with all physical and threshold cutoff faces kept.
This is a conservative horizontal-plus-vertical source process in
the frozen-position limit. Nevertheless its entire compact entropy
work is still

    d c_eta . T_* =J_r g_eta(Theta,g(y_2))/a_bar dy dr. (BSA10)

Here is a concrete strict sign check. Take a smooth nonzero initial
spatial density, incoming velocity u=0, and a nonnegative compact
smooth eta supported in (-3B_0/4,-B_0/4). Then eta(0)=0 and

    c_Gamma=int eta(w)Gamma(dw)>0,
    g_eta(theta,x)=lambda_A e^theta c_Gamma F_1(x)>0

where F_1(x)>0. For theta in a fixed interior interval and any
threshold r in (-B_0/2,0),

    J_r=r_0 lambda_A(e^theta-1)Gamma((−infinity,r))>0

where r_0>0. A nonnegative retained cutoff supported on a positive-
measure portion of these sets therefore has STRICTLY POSITIVE
integrated work in BSA10, despite the conservative balance BSA9
and the positive added vertical source.

This calculation tests precisely the proposed implication from
source absorption to vanishing or favorable whole work. It refutes
that implication alone. It does not test an argument using additional
sharp-profile fidelity, homogeneous growth, or actual source/label
overlap; those remain extra mathematical inputs.

## BSA5. The remaining concrete obligation

The ball source now has a positive normal original-threshold connector
with a paid original-U receiving trace. Its actual source boundary can
be absorbed while preserving all faces. The next missing estimate must
use more than that absorption: it must control the surviving horizontal
source work, its signed threshold/end faces, or provide a genuine
overlap/communication mechanism for the two actual colored source
populations. A positive vertical component and finite binary-current
mass alone do not imply such a bound.

Dependencies read in full: BVT1--6; RHF1--7; MC1--7; ABL1--7 and its
precise same-law/observation-limit scope; SLC1--5 for the original
whole-work diagnostic. All source identities and signs used above
are displayed explicitly.
