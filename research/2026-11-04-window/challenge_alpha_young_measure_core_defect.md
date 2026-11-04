# The zero-exponent finite-core limit retains covariance and an initial trace debt

Date: 2026-11-04. Author: `/root/core_challenge`.
Status: auxiliary compactness and exact limit calculation; independent audit requested.
Abbreviation: YCD. The complete target remains unresolved.

This note continues CSL at fixed core radius r and fixed selector width eta.
It does not transfer the old TSC occupation budget. The actual finite-core
densities are compact away from the initial time, so a genuine joint Young
measure can be used for the remaining coarse original-row product. Two debts
survive: a nonnegative selector covariance, and possible loss of the prescribed
initial fibre trace. Neither is removed by weak convergence of the fields.

## YCD1. Fixed parameters and clipping before the alpha limit

Fix r>0, eta>0, and a finite horizon H. Take a sequence alpha_j down to zero
of NCI/CSL sharp profiles U_j, their ACTUAL subsequential original coarse rows
k_j in [lambda,Lambda], and the smooth-selector laws Q_j. Write

    l=lambda/2, m=(lambda+Lambda)/2, e_I=1-2I,
    a_j^I=l on |w|<=r,
    a_j^I=m-(Lambda/2)e_I tanh(delta_w^2 U_j/eta) on |w|>r.

The initial tag is balanced. Its compact receiving law has

    E|U_j(0,Z_0)-I|<=C alpha_j.

After a subsequence the two compactly supported initial phase measures
mu_j^I converge weakly to measures mu^I, each of mass 1/2. Moving anchors
cause no problem here because the normalized anchors stay in a fixed compact.

Put F_j=clip_[0,1] U_j. The deterministic sharp range estimate underlying
AHB3 gives, on every fixed compact, |U_j-F_j|<=C_compact alpha_j. Its global
logarithmic-polynomial envelope and the uniform stable beta moment imply

    E_Q integral_0^H integral_(|w|>r)
       |delta_w^2(U_j-F_j)(t,Z_t)| nu(dw)dt <= C_(r,H) alpha_j,
    E_Q |U_j-F_j|(t,Z_t) <= C_H alpha_j.                    (YCD1)

These hold under every actual upper-stable law in use. To check the first
bound, apply the pointwise range envelope to Z_t and Z_t+(0,+/-w), then use
alpha_j<=beta/8 and

    alpha_j log(2+R) (2+R)^alpha_j <= C_beta alpha_j (2+R)^(beta/2).

The coarse mark integral of (1+|w|)^(beta/2) is finite, and the actual maximal
beta moment controls the phase factor.

Run instead the selector made from F_j, retaining the SAME k_j in all
observable original-row products. Couple the two laws with the same baseline,
potential proposals, marks and uniforms until their first disagreement.
The selector's Lipschitz constant is C/eta, so the compensation formula and
YCD1 give disagreement probability at most C_(r,eta,H) alpha_j. For bounded
clipped endpoint and coarse observables, this changes their expectations by
the same order. YCD1 separately pays the unclipped-to-clipped field change.
Thus the CSL signed functional changes by o(1). This is a quantified law
comparison, not a claim that clipping preserves the original equation.

For the remaining sections Q_j denotes this clipped-field selector law.
Its coefficients lie in the same fixed interval and its potential rate is

    M_r=Lambda nu(|w|>r)<infinity.

## YCD2. Uniform compactness of the actual tagged densities

Let S_t be the forward density semigroup of the additive l-stable kinetic
process. Its kernel G_t is a probability density for t>0, and depends
continuously in L1 on positive time and on the initial phase point. This
follows, for example, by Fourier inversion of its integrable characteristic
function and the explicit phase translations; no rough-coefficient theorem
is needed. Let p_j^I(t) be the tagged phase density, including tag mass 1/2.

The finite coarse perturbation has forward operator B_j^{I,*}, satisfying

    ||B_j^{I,*} f||_1 <= 2 M_r ||f||_1.

The literal interlaced construction gives its mild identity

    p_j^I(t)=S_t mu_j^I
       +integral_0^t S_(t-s) B_j^{I,*}(s)p_j^I(s) ds.       (YCD2)

In particular, for 0<epsilon<t,

    ||p_j^I(t)-S_epsilon p_j^I(t-epsilon)||_1
                                                     <= M_r epsilon. (YCD3)

The uniform beta moment makes the set of all probability measures
p_j^I(t-epsilon) tight, uniformly in j and t<=H. For fixed epsilon>0,
S_epsilon maps this tight family into a relatively compact subset of L1:
truncate the initial points to a compact set; their L1 kernel images form
a compact set by continuity; the convex hull of a totally bounded subset
of a normed space is totally bounded; the omitted mass is uniformly small.
Equation YCD3 therefore makes all p_j^I(t), delta<=t<=H, a relatively compact
L1 family for every delta>0.

Also

    ||p_j^I(t+h)-S_h p_j^I(t)||_1 <= M_r h.

Strong continuity of S_h is uniform on a compact subset of L1. The preceding
relative compactness thus gives uniform time equicontinuity on [delta,H].
Arzela--Ascoli in L1, followed by a diagonal extraction, proves

    p_j^I -> p^I in C([delta,H];L1(R^(2d)))
                              for every delta>0.          (YCD4)

This is an actual-law compactness statement. It is independent of any
regularity of the selector field or its original coefficient k_j. Denote

    p=p^0+p^1,       j=p^0-p^1.

The notation j for this signed density is unrelated to the sequence index
when it appears without a subscript.

## YCD3. Joint Young measure and its required consistency

Use any strictly positive integrable reference weight on

    (0,H) x R^(2d) x {|w|>r},

with the coarse measure nu(dw). The bounded quadruples

    (F_j(t,z), F_j(t,z+(0,w)), F_j(t,z-(0,w)), k_j(t,z,w))

take values in the compact set [0,1]^3 x [lambda,Lambda]. Extract a joint
Young measure pi_(t,z,w) on that set. One elementary construction takes
weak-star limits of a countable dense algebra of continuous functions of
the four entries, preserves positivity and the constant one, and uses the
Riesz representation theorem pointwise. The strictly positive reference
weight then permits every ordinary integrable test by dividing its density
by the weight.

Write its random entries as (y_0,y_+,y_-,k), and set

    d=y_++y_--2y_0,
    Fbar(t,z)=E_pi y_0,
    dbar(t,z,w)=E_pi d = delta_w^2 Fbar(t,z),
    tau(t,z,w)=E_pi tanh(d/eta),
    q(t,z,w)=E_pi[d tanh(d/eta)],
    h(t,z,w)=E_pi[k d].                                    (YCD5)

The central marginal does not depend on w. The receiving marginals are the
corresponding translations of the one-point Young measure of F_j. These
facts follow by testing functions of one entry and changing variables in z.
Increment evenness swaps y_+ and y_- when w is negated, and keeps k fixed.
In particular dbar,tau,q,h are even in w. These consistency constraints
must not be discarded if one later optimizes over putative Young measures.

Most importantly, h is the correlated moment E[k d]. It is not the product
of independently chosen limits of k and d, and k is NOT a free new row.

## YCD4. The limiting densities have an actual finite-core law

The selector coefficients converge weak-star to

    abar^I=l,                                          |w|<=r,
    abar^I=m-(Lambda/2)e_I tau,                        |w|>r.  (YCD6)

Pass the forward equation on smooth compact tests, using YCD4 for p_j^I,
weak-star convergence for the coefficients, and the uniform phase tails.
The interval [0,delta] contributes at most C_test delta and is then removed.
The limiting densities solve the forward equation with row abar^I and
initial measure mu^I.

This row is again a Borel finite perturbation of the same additive baseline.
Its literal interlaced construction is unique: condition successively on
the finite potential proposals and their independent uniforms. Uniqueness
of the mild equation also follows directly from the L1 bound 2M_r and
Gronwall. Thus p^I are the densities of that ACTUAL tagged law. In general

    tau != tanh(delta_w^2 Fbar/eta).

The class of smooth selectors is not closed under the alpha weak limit;
its finite-proposal realization class is closed.

## YCD5. Exact time-averaged signed functional

Let J_j(T) be the CSL signed functional, after the o(1) clipping-law change
paid in YCD1. Because the fields are clipped and r is fixed,

    |J_j(T)|<=C_(r,H),  0<=T<=H.

The initial contribution satisfies

    E[e_I F_j(0,Z_0)]=-1/2+O(alpha_j).

After a further subsequence J_j has a weak-star L-infinity(0,H) limit
J_lim. Testing against any integrable horizon weight and using Fubini gives
the following identity for almost every T:

    J_lim(T)=1/2+integral j(T,z) Fbar(T,z) dz
       +(1/2) integral_0^T integral_(z,w:|w|>r)
          [ j(t,z)(h-m dbar) +(Lambda/2)p(t,z) q ]
                                                    nu(dw) dz dt. (YCD7)

Here is why no terminal trace has been silently passed. Weak-star convergence
of F_j is in spacetime, while p_j^I converges strongly on every [delta,H].
This proves the endpoint term only after integration in T. The coarse time
integrals are uniformly Lipschitz functions of T and converge by the same
strong-density/Young-measure pairing. Finally delta down to zero is harmless
for the bounded coarse integrands. These facts prove YCD7 as an a.e.-T
identity; they do not claim convergence at an arbitrarily prescribed T.

Ellipticity of the correlated k still gives

    (1/2)[j(h-m dbar)+(Lambda/2)p q]
       >=(lambda/4)p E_pi|d|-C eta p.                     (YCD8)

Indeed |h-m dbar|<=((Lambda-lambda)/2)E|d|, |j|<=p, and
q>=E|d|-C eta. Integrating the last term costs C H eta r^(-sigma).

On any compact terminal-time interval [T_-,T_+] with T_->0, SCG's actual
two-jump common component has a uniform positive mass c_(r,T_-,T_+).
It applies either before the limit, or directly to YCD6. Therefore

    J_lim(T)+C H eta r^(-sigma)>=c_(r,T_-,T_+)
                                     for a.e. T in [T_-,T_+]. (YCD9)

For one fixed eta chosen sufficiently small, this is a strictly positive
limiting gate. The weak alpha passage has not paid it.

## YCD6. A nonnegative covariance survives the selector limit

The scalar monotonicity identity gives

    q-tau dbar
       =Cov_pi(d,tanh(d/eta))
       =(1/2)E[(d-d')(tanh(d/eta)-tanh(d'/eta))]>=0,       (YCD10)

where d,d' are independent copies under pi. Since d belongs to [-2,2],

    q-tau dbar >= c_eta Var_pi(d),
    c_eta=eta^(-1) sech^2(2/eta)>0.                       (YCD11)

The same identity and the Lipschitz constant eta^(-1) give an upper bound
eta^(-1)Var(d). Although c_eta can be very small, eta is fixed independently
of alpha, so its strict positivity is meaningful.

Replacing q by tau dbar in YCD7 would therefore erase the nonnegative term

    (Lambda/4) integral_0^T integral p(t,z)
                        [q-tau dbar] nu(dw) dz dt.       (YCD12)

This is not a notation issue: it is the covariance of the selector with
the microscopic centered velocity curvature. It can remain positive even
when F_j has a weak limit and the actual densities converge strongly.

## YCD7. Native source information gives a distribution, not its payment

For each alpha, the original native classical equation and the paid n limit
determine the core source distribution

    H_core,alpha=-T U_alpha
             -(1/2) integral_(|w|>r) k_alpha delta_w^2 U_alpha nu(dw).

This is an exact distributional definition from the original rows, not an
assertion that U_alpha has an absolutely convergent singular core generator.
Passing alpha in smooth compact tests gives

    H_core=-T Fbar-(1/2) integral_(|w|>r) h nu(dw),
    D_core=l L_(1,|w|<=r) Fbar-H_core
          =T Fbar+l L_(1,|w|<=r) Fbar
                         +(1/2) integral_(|w|>r) h nu(dw). (YCD13)

The constant-row core distribution is well defined on bounded Fbar by
transposition against smooth compact tests. The unknown coefficient-weighted
core is retained through H_core; it is not identified with kbar times that
constant-row distribution. Equation YCD13 supplies no sign or smallness.

There is also a separate boundary issue. Weak-star convergence on t>0 need
not preserve the values of F_j(0) on the singular initial spatial fibres.
The term 1/2 in YCD7 records their actual prelimit pairing. It cannot be
replaced by -integral j(0,z)Fbar(0,z) without a trace theorem.

For example, at the level of bounded-function compactness alone it is
possible that Fbar=1 a.e. on t>0 while the initial low fibre retains value
zero before the limit. Then dbar=q=h=0 and D_core=0 in the OPEN strip, yet
YCD7 would still be J_lim=1/2. This is a trace-loss illustration, not a
constructed native solution or a target counterexample. The backward native
PDE may exclude such a layer, but excluding it is additional mathematics.

Consequently even a vanishing interior distribution D_core would not alone
close the gate without a justified initial trace passage and removal of the
covariance term. Conversely the full derivative-free functional YCD7 retains
all three pieces automatically and remains the clean single obligation.

## What has changed

The fixed-r alpha limit now has an explicit actual law and an honest joint
original-row measure. Strong density compactness is available. What remains
is no longer a vague weak-limit concern: one must pay YCD7 using the native
homogeneous dynamics, including any microscopic covariance and initial
fibre trace loss. The finite-core density bound alone does not multiply a
rough original row through the singular core, nor does it establish that
these two defects vanish.

Inputs checked: CSL1--6 and its root audit; NCI and its audit; SCG's actual
common component; AHB3's pointwise logarithmic range envelope. No external
regularity theorem, source--receiver symmetry, or old-law budget transfer
is used.
