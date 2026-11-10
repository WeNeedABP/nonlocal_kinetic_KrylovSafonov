# Native color defects under the even refreshed gain

Date: 2026-11-10 UTC. Author: `/root/transport_alternative`.

Status: written auxiliary theorem; independent audit requested. This proves
the conditional-measure assertions in the previous window's final probe. It
does not estimate ERN9 or resolve the target.

## 1. Exact setting and sources

Use the actual first-source cohort, observed original birth coordinate `s`,
ordinary phase posterior `b`, and actual receiving version `b^tr` of ERN1.
The age interval is `0<c<A`, all actual times lie before the same true cap,
the cohort has finite mass `p<=1`, and its native ledger is

    r(M_c)<=4D,
    int_0^A int M_c q |b^tr(c,s,x,v+w)-b(c,s,x,v)|^2 nu(dw)dc <= D.   (EGD1)

Every actual later jump and every true-exit allowance from the source ledger
is retained. The original row is increment-even and stable-comparable of
order `0<sigma<2`, in dimension `d>=1`.

Take the SAME fixed finite even subchannel of ERN2:

    kappa(v)=epsilon_s r(v),   r(v)=c_(d,sigma)<v>^(-d-sigma),
    K(v,y)=kappa(v)[r(y)+r(2v-y)]/2,
    N_(c,i)(ds,dx,dy)=int K(v,y) M_(c,i)(ds,dx,dv)dy.                (EGD2)

Its mass is `int K(v,y)dy=kappa(v)` and `K(v,v+w)dw<=q nu(dw)`.
The reservation is already part of ERN; no second source is allocated here.
Write `N=N_0+N_1` and `beta=dN_1/dN`, a function of `(c,s,x,y)`.
All equations below concern finite measures in the displayed variables, not
assumed spatial densities. Conditional expectations may be defined on the
combined age/source/receiver measure; zero-measure fibers do not matter.

Exact inherited source versions:

- ERN, `research/2026-11-09-signed-current/notes/even_refreshed_risk_native_faces_and_transport_ledger.md`,
  blob `925e0cfa0a573dad110e80a968e440b4c627c9c2`;
  matching audit `audits/coefficient_audit_even_refreshed_risk_ledger.md`,
  blob `a39b9b806f9d56df3368b8fb95866321768248f6`.
- CFR, `research/2026-11-09-signed-current/notes/native_small_colored_flux_and_reaction_defects.md`,
  blob `02185e35f4e597933a3e33d227b5e1d211bf8cdb`;
  matching audit `audits/coefficient_audit_native_colored_flux_reaction.md`,
  blob `96bb8d101faac683cf653bb767d07dfc297a841b`.
- The unreviewed prior probe is
  `research/2026-11-09-signed-current/notes/final_probe_even_refreshed_colored_flux.md`.

The two matching audits and their full mathematical sources were inspected
for this extension. This note supplies its own conditional-measure proof.

## 2. One receiving channel pays its exact conditional variance

Define the finite measure on source, receiver and tag by

    dGamma=dc M_c(ds,dx,dv,di) K(v,y)dy.

Because K does not depend on the tag once `(c,s,x,v)` is fixed, conditioning
`I` on `(c,s,x,v,y)` under Gamma still gives `b(c,s,x,v)`. Conditioning once
more on `(c,s,x,y)` gives

    beta(c,s,x,y)=E_Gamma[b(c,s,x,V) | c,s,x,y].                   (EGD3)

Thus no observation-composed source or successor-jump trace is being used.
The actual single-channel receiving trace `b^tr(c,s,x,y)` is legal on Gamma
by the genuine channel domination. Conditional orthogonality gives

    int |b-b^tr|^2 dGamma
      =int |b-beta|^2 dGamma
         +int |beta-b^tr|^2 dc dN_c.                            (EGD4)

Both terms are nonnegative and the left-hand side is a subpart of EGD1.
Consequently the exact gain-weighted variance

    E_K(c)=int M_c(ds,dx,dv)K(v,y)|b(c,s,x,v)-beta(c,s,x,y)|^2dy

satisfies

    int_0^A E_K(c)dc<=D.                                        (EGD5)

The same projection, now applied to the tag itself, also gives at a.e. age

    r(N_c)=r(M_c kappa)+E_K(c).                                 (EGD6)

Indeed, `int K dy=kappa` makes the first conditional-variance term exactly
the incoming weighted risk. In particular

    int_0^A r(N_c)dc <= 4 ||kappa||_infinity A D + D.             (EGD7)

This strengthens no fine-copy continuity claim: the observation changes
the even gain's posterior, and ERN12--15 remain necessary for that face.

## 3. Exact colored defects and their all-order bounds

Keep ERN6's source-velocity flux and original-row production:

    Fcal_i=int v K(v,y) M_(c,i)(ds,dx,dv)dy,
    Gcal_i=int (L_q^v K)(s+c,x,v,y) M_(c,i)(ds,dx,dv)dy.

Write their uncolored sums as `Fcal,Gcal`. Each is absolutely continuous
with respect to N where it is multiplied by beta: the K-flux has finite
variation, and ERN4 gives `|Gcal_i|<=C N_i`. Define

    E_F=Fcal_1-beta Fcal,      E_G=Gcal_1-beta Gcal.               (EGD8)

Conditioning first at the actual source phase gives exact signed-measure
representations

    E_F=int v K(v,y)(b-beta) M_c(ds,dx,dv)dy,
    E_G=int (L_q^v K)(s+c,x,v,y)(b-beta) M_c(ds,dx,dv)dy.          (EGD9)

For `q_*=min(2,d+sigma)>1`, let `q_*'=q_*/(q_*-1)>=2`. The incoming
multiplier, not an actual moment assumption, supplies

    sup_v |v|^(q_*) kappa(v)<infinity,
    int |v|^(q_*) dGamma <= C A p.

Since `|b-beta|<=1`, its `q_*'` power is at most its square. Hölder on
the ENTIRE finite measure Gamma and EGD5 therefore give

    int_0^A ||E_F(c)||_TV dc
        <= C (A p)^(1/q_*) D^(1-1/q_*).                         (EGD10)

This is valid in all dimensions and at every stable order. The exponent
is `sigma/(1+sigma)` in dimension one below order one, and `1/2` when
`d+sigma>=2`. Vector total variation is first bounded by the integral of
`|v| |b-beta|` under Gamma, so no vector density is silently assumed.

ERN4 and Cauchy--Schwarz similarly give

    int_0^A ||E_G(c)||_TV dc <= C (A p)^(1/2) D^(1/2).           (EGD11)

All constants depend only on the structural data and the fixed source.
Neither estimate uses a first moment of the receiving Student or the
actual phase law, nor derivatives of the measurable physical coefficient.

## 4. The exact measure system and its limit

Substitution in ERN7 gives the complete two-color continuity system

    partial_c N+div_x Fcal=Gcal,
    partial_c(beta N)+div_x(beta Fcal)
        =beta Gcal+E_G-div_x E_F.                              (EGD12)

The source velocity v has not been replaced by y. This is a distributional
identity in `(c,s,x,y)`, with compact spatial tests and the same observed
birth coordinate. EGD10--11 make the last two signed measures small in
integrated total variation along a native family with `D->0`.

It does NOT follow that beta satisfies a renormalized transport equation.
The common field `a=dFcal/dN` is only integrable with respect to N; it is
not asserted to have any spatial modulus. A product rule for beta, or the
identification `Fcal=yN`, would be extra mathematical claims. Likewise,
weak convergence of EGD12 does not by itself identify limits of the
products `beta N`, `beta Fcal`, or the post-copy posterior.

## 5. Transport interface retained

For the same ERN observation, EGD9--12 permit a decomposition of its
observed color flux into a common-transport covariance and the convolution
of E_F. The latter has the bound EGD10 before a spatial derivative is
applied. At a positive fixed copy floor, the derivative kernel is bounded
and this component tends to zero. Its bound is not uniform at the fine
copy face, so the fine-scale limit cannot be exchanged using EGD10 alone.

The next nontrivial obligation is to control the common-transport
covariance and the entire age-integrated fine-copy defect in ERN9. A
possible alternative is a domination or regularity statement connecting
the product/even receiving gain with actual time-resolvent occupation,
strong enough to pass the weighted kinetic equations. No such domination
is claimed in this note.
