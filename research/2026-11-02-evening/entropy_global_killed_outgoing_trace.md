# A global outgoing trace for a genuinely velocity-stopped population

Date: 2 November 2026. Author: `/root/entropy_gate`.
Status: complete auxiliary corollary and global wedge calculation;
independent audit requested. Constants depend on the fixed velocity
exit level R. No original-law velocity tail has been discarded without
its actual stopping face.

Dependencies: MCT at `de6187d2933f0c5ab344f1c381c3dee87f99bb35`,
BVC at `f9866cb6fa3267a1dc5cacfbf70ccd098d9c7f33`, and ASR/LIW as
referenced in those notes. The original full row and original profile
are unchanged.

## GKO1. Add a broad velocity channel, then remove its information

Fix the genuine velocity exit level R and let mu_R(t) be the
unnormalized surviving one-particle law. Its hidden velocity is bounded
by R. For `0<a<=B h^sigma`, observe

`Y=X_t+hV_t+N_a`,
`Z=V_t+N_c`,

with the noises independent and isotropic stable. Choose ONE fixed
velocity-noise amplitude c sufficiently large compared with `R^sigma`
that the constant in BVC6 obeys

`C R^2 c^(-2/sigma)<=1/2`.                         (GKO1)

Let r_Y^R and r_full^R be the two unnormalized global Bayes risks.
Their exact variance decomposition and BVC6 give

`r_Y^R-r_full^R
 =integral p_(Y,Z)^R |Theta_R-theta_R|^2
 <=(1/2) r_Y^R`.

Therefore

`r_Y^R<=2 r_full^R`.                               (GKO2)

This is a justified reverse comparison for this deliberately broad
channel, not an ordinary data-processing inequality in the wrong
direction.

The invertible full-observation change `(Y,Z)->(Y-hZ,Z)` gives

`(Y-hZ,Z)=(X_t+h G_x, V_t+G_v)`,
`G_x=N_(a/h^sigma)-N_c`, `G_v=N_c`.

These are exactly MCT's allowed correlated reference coordinates. The
velocity marginal is the fixed p_c. For every fixed `0<delta<sigma`,
the spatial delta moment is uniformly bounded over
`0<a/h^sigma<=B`. Thus all MCT constants are uniform over this ENTIRE
amplitude wedge, including arbitrarily small positive a.

The unnormalized alive Bayes risk is at most the original un-killed
Bayes risk of the same full observation: use the original posterior
as a trial estimator, then restrict its nonnegative squared error to
the alive population. MCT therefore gives, with
`theta=min(log(1/h),1/alpha)`,

`sup_(0<a<=B h^sigma) integral_0^T r_Y^R(t,h,a)dt
 <=C_(R,B,T) ell(theta)/theta`,
`ell(theta)=log(e+theta)/log log(e^e+theta)`.         (GKO3)

There is no spatial cutoff, local position moment, or unrecorded
incoming-velocity tail in GKO3. Its fixed-R scope is essential. The
reference amplitude c and hence its source constants depend on R;
GKO3 does not by itself give an R-uniform original-law global bound.

## GKO2. Global amplitude identities are legal for this actual population

At each fixed t,h the surviving hidden measure is a genuine finite
positive measure. Its global risk is increasing in a and its half-band
debit is exactly

`e^R(t,h,a)=r_Y^R(t,h,a)-r_Y^R(t,h,a/2)>=0`.

The global fixed-shear amplitude telescope and ISR square-root response
apply without any localization error. Dynamically, the genuine stopped
equation has the original pre-exit row and its actual receiving exit
measure. Its risk-removal perspective is `(I-theta_R)^2>=0`. Hence
the exit sink is favorable in the ASR wide-wedge upper bound for the
positive amplitude debit. If an exit measure has atoms, integrate the
nonnegative risk derivative along each mass-removal segment. No
normalization of the alive law into a new martingale law is used.

Thus the ASR/LIW arguments may now be run GLOBALLY at fixed R with the
rate

`g(S)=ell(S)/S`, `S=log(1/h)`, `S<=1/alpha`.        (GKO4)

Ordinary information identities retain their signed exit terms; the
favorable risk sink does not assign those information terms a sign.

## GKO3. A still closer upper surface with a true critical budget

This improved rate permits a smaller inflation than LIW's power of S.
Write `L(h)=A h^(1+sigma)/(1+sigma)` and choose

`w(S)=(log S)^p`, `F(S)=(log S)^k`,
`p>2`, `k>p+2`,
`U(h)=L(h)F(S)`, `W(h)=U(h)-L(h)`.                 (GKO5)

Take H small enough that `S_H=log(1/H)>e^e`, `L<=U/4`, and
`U<=B h^sigma`. Direct differentiation gives

`W'/W=[(1+sigma)-F'(S)/(F(S)-1)]/h`,
`W'/W comparable to 1/h`.

For the normalized amplitude-average G and response J, the exact
global identity is

`D0 G+(W'/W)[r_Y^R(U)-G]=-J/W - nonnegative exit average`.

Monotonicity gives `r_Y^R(U)-G>=e^R(U)/3`. By the fixed-shear amplitude
telescope and ISR,

`integral_0^T |J|/W dt
 <= C_(R,B,T) [h F(S)]^(-1) sqrt(log F(S)) g(S)`.  (GKO6)

Here the absolute response can be kept inside its amplitude integral.
There is no cutoff-error term. Multiplication by w(S), integration on
`[0,T]x[h0,H]`, and the exact ASR face signs give three nonexponential
costs: the upper-horizon face `w(S_H)g(S_H)`, the weight derivative
`integral_(S_H)^infinity w'(S)g(S)dS`, and the response integral

`integral_(S_H)^infinity
          w(S)g(S)sqrt(log F(S))/F(S) dS`.

The weight-derivative cost is bounded by a constant times the first
cost. The response integrand is asymptotic to

`(log S)^(p-k+1)/[S sqrt(log log S)]`.

It is integrable precisely under the strict condition `k>p+2` used
here. Its tail is bounded by
`C (log S_H)^(p+2-k)/sqrt(log log S_H)`.
The initial-time face is bounded by `C integral_0^H w(S)dh`; the
terminal-time and lower-horizon faces are favorable. We obtain

`integral_(h0)^H integral_0^T
               w(S)e^R(t,h,U(h)) dt dh/h
 <= C_(R,B,T) [ (log S_H)^(p+1)/(S_H log log S_H)
              +(log S_H)^(p+2-k)/sqrt(log log S_H)
              +H^(1/2) ]
 =: B_R(H) ->0`.                                  (GKO7)

The estimate is uniform in alpha,h0 while
`log(1/h0)<=1/alpha`. All constants may depend on the fixed choices
R,B,p,k and the structural data.

Finally,

`integral_(S_H)^infinity g(S)/w(S)dS
 <= C (log S_H)^(2-p)/log log S_H <infinity`.

Cauchy--Schwarz therefore pays the global CRITICAL product

`integral_(h0)^H integral_0^T
      sqrt(r_Y^R(t,h,U)e^R(t,h,U)) dt dh/h
 <= sqrt(B_R(H))
    [C (log S_H)^(2-p)/log log S_H]^(1/2) ->0`.     (GKO8)

The actual entire projected residual response has the smaller factor
`C/[h F(S)]`, so its absolute integral is also paid. The constant-
amplitude restart additionally pays
`integral w(S) U(h)D_Y^R(t,h,U) dt dh/h`.

For example p=3,k=6 places the paid surface at

`U(h)=L(h)[log log(1/h)]^6`.

This surface remains strictly above the characteristic one, but is
closer than `L(h)[log(1/h)]^epsilon` for every fixed positive epsilon.

## GKO4. Retained obligations

The improvement is global at fixed genuine velocity exit R. Removing
that exit requires its actual endpoint/sink estimate and the R
dependence of the constants; GKO3 is not a uniform-in-R theorem.
The surface a=L(h) remains characteristic. The exact band-risk
derivative from LIW12 is still present when the inflated surface is
compared with L, so no absolute natural-curve trace follows merely from
GKO7--8. The original full-row Hölder target remains unresolved.
