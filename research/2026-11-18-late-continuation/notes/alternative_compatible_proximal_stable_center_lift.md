# A compatible true proximal envelope inherits the full stable source

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **PJL31**, version 2. Version 1 is preserved under `../versions/`.
Status: complete proposed smooth true-minimizer identity and conditional
actual-law budget; independent audit requested. No overlap or rough
contact passage is asserted.

The time-compatible metric in GPM31 permits a different comparison
law from the Brownian fan. Give its center a genuine stable velocity
row evaluated at the current true minimizer. A center jump has a
literal candidate receiver with exactly the same penalty. The
envelope then inherits the original full source, with an additional
nonnegative minimization-gap reserve. Its height budget has no
Brownian negative-curvature cost depending on the penalty size.
The price is that this is a new rough kinetic center law, so the
Gaussian fan and Stein identities are no longer available.

## 1. Fixed focus, true minimizer, and exact derivatives

Use GPM31 v2,
`native_gibbs_and_focused_proximal_material_identities.md`, blob
`db1838f7ef3cd7e08d9779353866b942be60807e`, whose full compatible-
metric calculation was read and independently audited. The metric
was proposed by `/root`; this note adds its full original-row jump
comparison, rather than a new material cancellation claim.

In arbitrary dimension d, fix delta,b>0 and a focus time T_*. Put
`s=t-T_*` and

    Q_t(x,c;y,v)
      =|x-y-s(c-v)|^2/(2delta)+b|c-v|^2,
    U(t,x,c)=inf_(y,v) [h(t,y,v)+Q_t(x,c;y,v)].          (PJL1)

Assume h>=0 and the regularity needed for a true smooth unique
minimizer `(Y,V)` on the live center region. Receiving envelope
values are always the global infimum, including all possible
receivers. No Gibbs mean or completed noncontact point is used.
At a true minimizer, stationarity and differentiation give

    grad_x U=grad_y h(t,Y,V),
    grad_c U=grad_v h(t,Y,V),
    (partial_t+c dot grad_x)U=Th(t,Y,V).                (PJL2)

In particular the second equality includes the cross term of the
compatible metric; its center derivative is
`2b(c-V)-s grad_x U`, exactly the receiving h_v derivative.
The focus and penalty parameters remain fixed during all time
derivatives in the experiment.

## 2. Every true center mark has the same-penalty candidate

For a physical velocity mark w, the candidate `(Y,V+w)` at the new
center `(x,c+w)` satisfies the exact identity

    Q_t(x,c+w;Y,V+w)=Q_t(x,c;Y,V).                      (PJL3)

Define its nonnegative minimization gap

    G_w=h(t,Y,V+w)+Q_t(x,c;Y,V)-U(t,x,c+w)>=0.           (PJL4)

Since `U(t,x,c)=h(t,Y,V)+Q_t(x,c;Y,V)`, this is equivalent to

    U(t,x,c+w)-U(t,x,c)
                   =h(t,Y,V+w)-h(t,Y,V)-G_w.           (PJL5)

Suppose the original source row is
`lambda<=k(t,y,v,w)=k(t,y,v,-w)<=Lambda`. At the center use

    q(t,x,c,w)=k(t,Y(t,x,c),V(t,x,c),w).                (PJL6)

This is an admissible increment-even row. It is evaluated at one
true sending minimizer and is not refitted at the receiving center.
Pairing PJL5 at w and -w gives the EXACT full generator identity

    (partial_t+c dot grad_x+L_q)U(t,x,c)
       =(T+L_k)h(t,Y,V)-integral q(t,x,c,w)G_w nu(dw).
                                                               (PJL7)

No source-receiver symmetry of k is assumed. Evenness merely
identifies half the sum of the two gap integrals with one full
integral. All marks, including all large receivers, remain present.

For a direct integrability convention, assume at a fixed classical
stage that h is smooth and has receiving growth of some degree
beta<sigma, as in a bounded classical field with the small-power
native barrier. The gradient equality in PJL2 makes G_w quadratic
at zero. At large marks, nonnegativity of U gives
`G_w<=h(t,Y,V+w)+Q_t(x,c;Y,V)`, which is integrable against nu.
The same candidate bound makes the receiving envelope integrable.
Thus PJL7 is an ordinary complete mark identity, not a difference
of undefined one-sided integrals.

## 3. A new actual kinetic center experiment and its budget

If the original pointwise source has the stronger form

    (T+L_k)h<=A-R_native,       R_native>=0,

then PJL7 yields

    (partial_t+c dot grad_x+L_q)U
       <=A-R_native(t,Y,V)-integral q G_w nu(dw).        (PJL8)

Consider ANY existing actual kinetic center law with `X'=C` and
the predictable compensated velocity row PJL6. This note does not
prove martingale-problem existence for arbitrary merely Borel
compositions. At a continuous classical stage the usual positive-
baseline finite-annulus construction may be used when its stated
generator-continuity hypotheses hold. Otherwise existence is an
explicit premise of this budget.

Stop only at an honest exit from the region in which the ORIGINAL
source is valid at its true minimizing phase, and retain the
literal nonnegative receiving U there. Localization and Dynkin's
formula give

    E U_(T wedge tau)
      +E integral_0^(T wedge tau) [R_native(t,Y_t,V_t)
                    +integral q(t,X_t,C_t,w)G_w nu(dw)]dt
                           <=E U_0+A T.                (PJL9)

If the original source has no strict reserve, set R_native=0.
At a fixed stage with global phase growth beta<sigma, the envelope
also satisfies `U(t,x,c)<=h(t,x,c)` by the zero-penalty competitor.
The usual stable maximal moment of any degree strictly between
beta and sigma then justifies the stopped uniform-integrability
passage. Alternatively PJL9 can be retained at its localized
nonnegative scope with the actual boundary value displayed.

The displayed bound is independent of b and delta APART FROM its
actual entrance value. If one has a common finite entrance seed
for that value, no term of size `b^(sigma/2)U^(1-sigma/2)`, no
center Brownian Hessian cost, and no spatial-radius Gronwall term
appears. The gap G_w is a positive reserve of this NEW experiment;
it is not automatically the original positive receiving-curvature
integral P_R. Such a comparison would require another argument.

## 4. Geometry and the remaining scope

The ordinary pointwise bounds are

    |C-V|^2<=U/b,
    |X-Y-s(C-V)|^2<=2delta U.                           (PJL10)

For example PJL9 gives corresponding time-integrated and fixed-
time mean-square errors whenever its entrance is uniformly bounded.
As b increases and delta decreases, the true minimizer is close
to the actual kinetic center on events of bounded U. These are
actual-law height consequences; no conditional selector derivative
or common-clock density has been inserted.

Several material limitations remain. The center row in PJL6 is
rough and state dependent. For two different native deficits their
minimizing phases, and hence their center rows, can differ. This is
neither the old Brownian center law nor automatically the original
CPB common immutable-tag law. Gaussian bridge/Stein formulas, their
completed-current floor, and budgets under those other laws cannot
be transferred to it. Communication or overlap of the resulting
kinetic center populations remains an independent obligation.

Likewise GPU31's global-uniqueness restriction and its noncontact
receiving defect remain. PJL7 is stated at genuine smooth sending
minimizers. It supplies no actual-law passage through a rough
multivalued graph, no source at a Gibbs barycenter, and no source
at an intermediate point added by completion. If T_* is varied,
the selected row and actual law can vary with it; no diagonal
receiving trace follows from the interior budgets by Fubini.

The new exact resource is full-row source inheritance with the
literal same-penalty jump receiver and its positive gap. The
unrestricted kinetic Hölder problem and the integrated PES/CRV
history signs remain open.

## 5. A CPB margin row also pays the full true-contact curvature

This version-2 strengthening was proposed by `/root/native_current`
and independently reconstructed here. It remains at the same smooth
true-contact and existing-actual-law scope as Sections 1--3.

Write `a_w=delta_w^2 U`, `A_U=integral |a_w| nu(dw)`, and choose
an even positive receiving regularizer `r_0(w)` with finite nu
integral, for example `min(|w|^2,1)`. At a fixed positive smoothing
parameter epsilon, use the new center row

    q_U(w)=(Lambda+lambda)/2
              -(Lambda/2) a_w/sqrt(a_w^2+epsilon^2 r_0(w)^2).
                                                               (PJL11)

It lies in `[lambda/2,Lambda+lambda/2]`, is increment even, and
depends on the actual center envelope. For EVERY original row
`lambda<=k(w)<=Lambda`, elementary scalar minimization gives

    (L_qU-L_k)U<=-(lambda/4) A_U+C Lambda epsilon,       (PJL12)

where `C=(1/4) integral r_0 nu` is one valid constant. Indeed the
exact enlarged-interval minimizing row gives the coefficient gain
`-(lambda/2)|a_w|` before the factor 1/2 in the paired generator,
and smoothing that minimizer costs at most
`(Lambda/2)epsilon r_0(w)` at that same scalar level.

With the original row still evaluated at the TRUE original contact,
PJL7 and PJL12 imply

    (partial_t+c dot grad_x+L_qU)U
       <= A-R_native(t,Y,V)-(lambda/4)A_U
                  -integral k(t,Y,V,w)G_w nu(dw)+C Lambda epsilon.
                                                               (PJL13)

The two literal receiver identities PJL5 also imply

    delta_w^2 h(t,Y,V)=a_w+G_w+G_-w,
    A_h(t,Y,V)<=A_U+2 integral G_w nu(dw).               (PJL14)

Consequently the reserve in PJL13 pays the full original curvature:

    (lambda/4)A_U+integral k G_w nu
                >=(lambda/4) A_h(t,Y,V).               (PJL15)

It is also at least
`(lambda/8)(A_U+A_h)+(lambda/2) integral G_w nu`, so simultaneous
positive portions can be kept if useful. These are alternatives
obtained from the SAME reserve, not separate credits to be added.

Any existing actual center law with the row PJL11 therefore has
the stopped budget PJL9 with the additional reserve
`(lambda/4)A_h(t,Y,V)` and with `A` replaced by
`A+C Lambda epsilon`. The ellipticity tuple is enlarged only by
fixed factors. The height and full receiving-curvature budget are
independent of b and delta apart from the actual entrance value.

This strengthens the true-contact source resource. It supplies no
control of h or A_h at completed NONCONTACT points across a spatial
Maxwell gap. It also supplies no common component for two center
populations with different q_U rows. In a rough nonunique envelope,
the lower-test viscosity assertion can be formulated separately,
but it is not an actual-law Dynkin theorem: downward corners may
have infinite pointwise A_U, and a source passage for a law visiting
them needs its own proof. No such passage is hidden in PJL13--15.

## 6. Actual absolute material work on this new law

At the same smooth scope the full curvature reserve also pays
absolute material work at the selected TRUE contact. This further
observation is due to `/root/native_current`. Assume A>=0 and write
`q_+=Lambda+lambda/2`. The original source bound gives

    (Th(t,Y,V))_+<=A+(Lambda/2)A_h(t,Y,V).

Since the center material derivative of U is exactly Th by PJL2,
Dynkin's formula with the literal nonnegative stopped U gives

    -E integral Th(t,Y,V)dt
                <=E U_0+(q_+/2) E integral A_U dt.

Combining these two statements yields

    E integral_0^(T wedge tau) |Th(t,Y_t,V_t)|dt
       <=E U_0+2AT+Lambda E integral A_h(t,Y_t,V_t)dt
                                      +(q_+/2)E integral A_U dt. (PJL16)

The right side is controlled by the simultaneous reserve following
PJL15 and the actual entrance value. Its constants contain no
penalty-scale derivative. It remains a work estimate on THIS new
center law at its actual contacts. It is not a bound along an
independent common-characteristic bridge, along Brownian fans,
at completed spatial-gap points, or under either original native
tag law without a separate lawful comparison.
