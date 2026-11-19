# Lower tails and explicit constant-row forecast sources

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: auxiliary source refinements; independent audit requested.
The lower-tail observation was proposed by `/root`. The full constant-row
version is an application of the already audited LRS32 scalar inequality
to the forecast envelopes made source-valid in this window.

This note is complementary to, and does not modify, the frozen
`mollification_native_unpenalized_forecast_source.md`, blob
`7443eef58ed34609c5903da684867b796b495b6b`. In particular the older
choice of an upper outer row is valid but has an avoidable cap-dependent
error. The present lower-tail comparison retains all original receivers.

Dependencies read:

- VSG32, blob `d886512797f8cd866949ad27751d2138b5a099c5`, Sections
  1--5, reproducing the complete audited LRS scalar inequality and its
  full radial source integral;
- LRS32, `receiving_constant_lower_row_contact_source.md`, blob
  `83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`, as reconstructed in
  VSG32, with matching audit `a65c0c3c9d87df9fcb88f97407fb570c4ab1df9a`;
- `mollification_actual_velocity_centered_own_envelopes.md`, blob
  `e3d6739e9df49ca7627dc86da13137b719e9e7fb`, with independent audit
  `3716c0fcca8d8326c92957cdad03bfb568a040ca`;
- fixed-alpha B=0 low-contact source compactness, blob
  `a7891e9874695bb812581a646451052eaea9d408`, independently audited
  at `082882109a0345753ba3b2e51977191f3b2d65d0`.

Write nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Let g>=0 be a complete
original receiving field with source (T+L_k)g<=s on its valid senders,
where lambda<=k(w)=k(-w)<=Lambda. All generators below have the paired
factor one half.

## 1. Exact scalar improvement on the outer tail

At a true forecast contact use the notation

    a=delta^2 U(output),      d=delta^2 g(contact),
    G=G_w+G_-w=d-a>=0.

The source-valid envelopes have no explicit receiving-penalty defect.
For

    q_low=lambda/2,   q_high=Lambda+lambda/2,
    q_*(a)=(Lambda+lambda)/2-(Lambda/2)sign(a),

the audited widened-selector inequality is

    q_* a-kd <=-(lambda/4)(|a|+|d|)-(3lambda/4)G.    (L1)

The lower row equals q_* when a>=0. When a<0 its additional cost is
exactly Lambda a_-. Thus, on EVERY mark,

    q_low a-kd
       <=-(lambda/4)(|a|+|d|)-(3lambda/4)G
                                                     +Lambda a_-. (L2)

Global nonnegativity gives a_-<=2U(sender), without a cap bound.
Consequently, replacing the minimizing row by q_low on |w|>R costs
at most

    [Lambda |S^(d-1)|/sigma] R^(-sigma) U(sender).    (L3)

This is the FULL outer tail, not an omitted receiver integral. It is
linear in the actual own sender height and independent of sup g, a
native cap level L, or 1/alpha. The full original curvature and G
reserves from (L1) remain.

## 2. Upper core, lower exterior: an explicit linear source law

Suppose the output jump is J_c w=(cw,w), and the envelope is

    U(t,Y,V)=inf_(a,v)
       [g(t,a-c(t)v,v)+Q|Y-a|^2+B|V-v|^2],
    c(t)=T_*-t,       Q>0, B>=0.                     (L4)

For B=0 the unused variable V may be dropped. On a guarded low strip
all contacts are source-valid; for native B=0 use the now-audited
fixed-alpha compactness theorem before choosing the classical index.
Set

    K(t)=Q c(t)^2+B.

Semiconcavity gives a<=2K(t)|w|^2. Replacing q_* by q_high costs
Lambda a_+ and hence, after the paired integral over |w|<=r, at most

    e_core(t)=[Lambda |S^(d-1)|/(2-sigma)]
                                  K(t) r^(2-sigma).  (L5)

Choose the entirely state-independent row

    q_r(w)=q_high  if |w|<=r,
           q_low   if |w|>r.                         (L6)

It is increment-even and lies in the same widened interval for every
r>0. Combining (L1)--(L5) gives

    partial_t U+L_(q_r,Jc) U+Res
       <=s+e_core(t)+a_r U,
    a_r=[Lambda |S^(d-1)|/sigma]r^(-sigma),            (L7)

where Res retains lambda/8 times both full absolute curvatures and
3lambda/8 times the full paired receiving gap. No conditional-label
Jensen error is necessary: both labels use the same deterministic row.

The associated source law is explicit. Let L^(r) have Levy measure
q_r(w)nu(dw), set dV=dL^(r), dY=c(t)dL^(r), and X=Y-c(t)V.
Then dX=Vdt and every physical velocity jump is an original-sized w.
One may couple the two starts by any actual coupling of copies of
this additive law; the source inequality holds in the joint filtration
when their marginal drivers retain the stated compensators. Independent
copies or identical drivers are immediate legal choices. No original
kernel has been replaced in its source term: (L7) is the explicitly paid
comparison to the new row.

After guarded output convolution, the same linear inequality holds.
Convolution preserves U>=0, the semiconcavity bound and the source
constant; it simply averages the already retained original costs.
The constant output row commutes with this spatial convolution. At the
native low strip, time regularity and the honest stops are precisely
those in the cited fixed-stage source notes. For bounded cap fields,
standard stopped Dynkin is immediate after that smoothing; for uncapped
subcritical growth use the same moment/UI passage as VSG. One must not
assert an unstopped source outside the contact-valid strip.

For true stopped height y(t) and full paid reserve, (L7) yields

    y(t)+paid reserve <=birth+int_0^t [s+e_core]du
                                      +a_r int_0^t y(u)du.

Hence, with the harmless structural enlargement needed to include the
reserve as well as the height,

    sup_(t<=T)y(t)+paid reserve
       <=C exp(a_r T)[birth+sT+int_0^T e_core(t)dt].  (L8)

No literal post-exit height is deleted. Dead records contribute to y
but generate no new source; their nonnegativity justifies the displayed
upper bound by the full stopped y.

For B=0 and c=T-t or c=-t, choose r=kappa T^(1/sigma), with fixed
kappa>0. Then a_r T is a fixed constant and

    int_0^T e_core dt = C_kappa Q T^(2+2/sigma).      (L9)

Thus the same forecast height scale as the nonlinear selector is
obtained with an explicit additive source law and no cap-dependent
outer-tail error. This does not improve that scale by itself.

## 3. A full lower constant row and the original contact support

There is a second direct route, using the ORIGINAL contact minimum
rather than just output semiconcavity. Hold the original x fixed and
replace v by v+w in (L4). Its forecast a=x+cv changes by cw, so the
quadratic penalty changes in both coordinates. Add the w and -w
competitor inequalities. The linear penalty increments cancel, giving

    d>=-2K(t)|w|^2.

Since g>=0, also d>=-2g(contact). Thus on ALL marks

    d_-<=2 min(K(t)|w|^2,g(contact))
                             <=2 min(K(t)|w|^2,U).   (L10)

This is a lower bound for the original d, not a false lower Hessian
bound for the semiconcave output a.

The audited LRS/VSG scalar inequality is

    q_low a-kd
       <=Lambda d_--(lambda/4)(|d|+|a|+G).           (L11)

The exact radial integral of (L10), including the paired factor, is

    K0 K(t)^(sigma/2) U^(1-sigma/2),
    K0=Lambda |S^(d-1)|[1/(2-sigma)+1/sigma].        (L12)

Consequently the full constant row q_low on EVERY mark satisfies

    partial_t U+L_(q_low,Jc)U+Res_low
       <=s+K0 K(t)^(sigma/2) U^(1-sigma/2),           (L13)

with lambda/8 reserves for all three quantities |d|, |a| and G.
The lower G coefficient compared with (L7) is intentional. The law
is now the usual full isotropic q_low-stable additive kinetic law.

For convolution, concavity gives average(U^(1-sigma/2))
<=V^(1-sigma/2), while the constant generator commutes. The same honest
stopped source passage therefore gives the Bihari estimate

    sup_(t<=T)y(t)+paid reserves
       <=C[ birth+sT+
                 (int_0^T K(t)^(sigma/2)dt)^(2/sigma)]. (L14)

For c=T-t or -t this is at most

    C[ birth+sT+Q T^(2+2/sigma)+B T^(2/sigma)].       (L15)

This recovers the earlier exponents by a direct constant-law argument.
It adds no smoothing assumption on the arbitrary original measurable
row. All smoothing concerns the output test or the original classical
stage, and every original receiver remains in d and G.

## 4. If a finite-annulus selector is still useful

One may instead keep the finite-annulus nonlinear selector from the
earlier own-envelope construction, with q_high on the core and q_low
on the entire exterior tail. The proposal construction is unchanged:
both outside pieces are deterministic even Levy rows, and the finite
annulus retains its bounded smooth self-consistent coefficient.

On the annulus |w|>r, the combined spatial/contact/label conditional
Jensen debit can be bounded linearly by the complete conditional own
height, because C-|A|<=4 H_M. Its integral is at most

    [Lambda |S^(d-1)|/sigma]r^(-sigma) H_M.          (L16)

The tail comparison (L3) has the same form. Thus one obtains a linear
Gronwall bound uniform in a cap L; the exponential rate remains of
order r^(-sigma). If spatial smoothing and labels are conditioned in
two separate steps, the two legitimate bounds add only a structural
factor. Neither version permits dropping this rate.

## 5. Native homogeneity and the remaining obstruction

For raw native fields alpha h, use penalties alpha Q and alpha B.
Every source, curvature and gap in (L7) or (L13) scales by alpha;
in (L12) this follows from

    (alpha K)^(sigma/2)(alpha U)^(1-sigma/2)
                                             =alpha K^(sigma/2)U^(1-sigma/2).

One may cap the raw field at a fixed value, equivalently cap h at a
level of order 1/alpha, without reintroducing a cap-sized outer-tail
debit. The low-strip contact and source requirements still apply.

The unresolved issue remains quantitative communication versus the
original normalized source C0T, and evaluation at actual original
contacts rather than arbitrary center states. Explicit additive center
densities do not by themselves identify or regularize the contact map.
The linear Gronwall estimate retains exp(C r^(-sigma)T); no relative
rare-cohort gain is inferred by replacing that factor with one.
