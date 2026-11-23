# Independent audit of smooth-sender contact curvature and transport

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Identifier reviewed: **SCT35-contact**.

## Source and verdict

Reviewed `notes/contact_smooth_sender_full_curvature_and_transport.md`,
exact Git blob `6e69d1a3d21569575f51f48cbbe9d3b5acf35bf3`.

**Verdict: NO_GAP_FOUND under the explicit smooth-sender domination
premise S1 and the stated fixed classical-stage/source-legality order.**
No source repair was requested.

This is a contact-law estimate for full paired velocity curvature,
absolute material derivative, and the original coefficient residual
tested on the own changing feature. It does not estimate the original
field between contacts, nor identify the contact law as an original
occupation. The two dominations in S1 must be checked for the actual
reference carrier used in an application.

## 1. Signed material derivative and its orientation

GQL35's exact varying-quadratic identity gives

    average YG(y_i)=YU(z)-v_q V_Q.

In elapsed reference time, physical Y is
`-partial_r-Cz dot grad`, with C=-B. For smooth compact w,

    integral w YU=integral U[partial_r w+div(Cz w)]
                =-integral delta D_C w.

The constant term integrates to zero. Thus the sign in S4 is correct.
The first domination in S1 pays the variance term because
`0<=V_Q<=delta`; the second pays the integration-by-parts term.
Using the live bound `integral delta d rho_r<=q(r)E_alpha`
gives S5, with h q_f(1+v_q). It is a signed expectation bound,
not yet an estimate of the expectation of the absolute derivative.

## 2. Both signs of the complete paired curvature

At a genuine contact y, G(y)=U(y), while G<=U at all receivers.
Since U=p-Gamma with Gamma convex, its second difference is at
most the corresponding quadratic difference. Also G<=1 globally.
Consequently

    (delta_w^2 G(y))_+
        <=min(q K_0|w|^2,2[1-G(y)]).

Splitting the radial integral at the equality of these two terms
gives `P(y)<=C q^beta[1-G(y)]^gamma`. Average over the contact
weights, use concavity, then S1 and Jensen for the live
subprobability. The result is

    integral P dmu^w <= C M_w integral_0^h
                          q(r)^beta[q(r)E_alpha]^gamma dr
                     <=C M_w h q_f E_alpha^gamma.

The exponent identity beta+gamma=1 is decisive here and verifies S7.

For the negative part, ellipticity gives
`L_kG<=Lambda P-lambda N`. The one-sided source inequality
then implies

    lambda N<=Lambda P-L_kG
             <=Lambda P-YG+A alpha-B_G.

Integrating, retaining the signed YG estimate, and dropping only the
nonnegative birth proves S9. The proof keeps all receiving marks;
no short-mark curvature is substituted for the complete integral.

Absolute values of L_kG and (L_k-L_lambda)G are bounded by structural
multiples of P+N. This proves S10. From the source,
`(YG)_+<=|L_kG|+A alpha`; combine it with
`integral |YG|=2 integral(YG)_+-integral YG`
and S5 to obtain S11. Hence the one-sided source is indeed enough
for this absolute material-derivative conclusion, unlike the separate
absolute original-drift corollary in GQL35.

All positive and negative parts are finite at the fixed classical
stage: the legal contact region is compact there, local C2 controls
small marks, and bounded G controls the large tail. The resulting
bounds, rather than the stage-dependent derivatives, survive the
stated limits.

## 3. Smooth transformations and the changed-feature test

Taylor expansion of Phi at the common source value gives S12:

    |delta_w^2 Phi(G)|
       <=||Phi'|| |delta_w^2 G|
          +(||Phi''||/2)(|Delta_wG|^2+|Delta_(-w)G|^2).

The complete GQL birth bound pays the squared terms. Lower
ellipticity converts weighted jump energy to the unweighted
curvature integral if needed. The ordinary chain rule and S11 pay
the material derivative. The Lipschitz bound for Phi and
`e<=delta` prove S13.

For the residual kernel k-lambda, the pointwise product formula is

    L_(k-lambda)((G-1)phi)
      =(G-1)L_(k-lambda)phi
        +phi L_(k-lambda)G
        +integral Delta_wG Delta_wphi(k-lambda)nu(dw).

This has exactly the three terms in S14. The first is bounded by
the contact deficit times the uniformly bounded operator on the
fixed smooth test. The second is S10. For the third, integrated
Cauchy--Schwarz and k-lambda<=k give

    |cross term|
      <=[integral Gamma_k(G)dmu^w]^(1/2)
         [integral Gamma_(k-lambda)(phi)dmu^w]^(1/2)
      <=C_(w,phi) sqrt(q_f E_alpha).

The first factor uses S1 and the unweighted consequence of GQL's
weighted full birth bound; the second is bounded by smoothness,
boundedness, full-tail integrability of phi, and the mass bound
M_w h. This proves S15, including its extra small contact-deficit
term already absorbed in the displayed bound. The same reasoning
works for Phi(G)-Phi(1), using its Lipschitz energy bound.

This is a legitimate estimate for a changing feature. It is obtained
from exact pointwise collision identities and contact-source
estimates, not by applying a fixed-test distribution bound to an
uncontrolled derivative of G.

## 4. Parameter limit and exact unresolved term

For q_f=alpha^(r_*) with r_*>0 and c+r_*<1, every displayed right-hand
side tends to zero: E_alpha tends to zero, while
q_f(1+v_q)E_alpha is controlled by the positive polynomial power of
alpha against v_q=O(log(1/alpha)). With q_f fixed that last factor
requires a separate order-dependent check; the source note correctly
does not discard it.

The remaining stress pairing probes original field values and
derivatives along segments from reference senders to contacts.
Neither S1 nor S9--S15 supplies this off-contact control. A common
sender may be used for two colors only after its two actual reference
dominations are checked. A nonlinear companion is covered only if
its transformation, derivatives, receiving floors and tails satisfy
the explicitly required hypotheses. The note makes no silent
conversion between these laws or features.

