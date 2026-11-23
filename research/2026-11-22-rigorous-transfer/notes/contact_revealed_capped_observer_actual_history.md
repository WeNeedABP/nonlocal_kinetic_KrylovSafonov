# One actual history with an independent capped future covariance observer

Date: 22 November 2026. Author: /root/contact_envelope.
Identifier: **RTO35**.
Status: proved observer/law interface and same-prior constant-floor
copy comparison, using the exact antecedents below. Independent audit
requested. The selected excess-row current remains unproved.

## 1. Complete antecedents and fixed data

The following complete sources were read:

* CFC35, challenge_capped_future_covariance_superpolynomial_passive_face.md,
  exact **9b4d41fb047eb8281481c3d0de39505b6f4ad87a**;
* NFR35, challenge_near_full_constant_floor_decision_reserve.md,
  exact **458d6c63c06528355ea2416674d9b95c0b6781ea**;
* JFD35, communication_extreme_native_decision_signed_fine_face.md,
  exact **e464489feb7334c92d9ae3ddd0171bf1a6dbb576**;
* ZBF35, communication_future_height_buffer_strict_negative_face.md,
  exact **f406000a830a2ce23c582918ed7f6df7c1128edd**;
* SLO35, exact **4ffe43a1adbaaf37816e643bd8aa0240c35c258b**,
  and TIO35, exact **8b88649b246bf7942c5861a6a5e24dd00474283e**.

The identifiers and exact blobs, rather than any shortened descriptive
filename, specify the authoritative inputs.

Fix one finite classical capped stage on [0,S], with
0<T_0<T_1<S, full stable floor a>0, one finite controlled annulus,
and both original source constraints

    (Y+L_q)f_i+delta_source J_i<=C(t)+eta,  eta>0.

The reference row has the stronger C(t) bound. Keep ZBF's common buffer

    b(t)=int_t^S(C(s)+2eta)ds,  fhat_i=f_i+b(t),
    s(t)=exp[-beta_h b(t)],  beta_h=B/H.

Thus the SAME feasible rows give shifted source at most -eta.
The constant gray term remains R(1+ell), ell=exp(-B).

Choose R>=cosh(B/2)+2exp(5B/2), and put

    kappa_R=1-exp(5B/2)/(R-cosh(B/2))>=1/2,
    c=kappa_R a.

These parameters, the terminal band, variance cap amplitude A>0
and terminal weights are fixed before constructing the law.

Use the common free-transport chart, so a physical velocity mark
acts by L_t w=(-tw,w). All source fields, priors and active sets
are pushed through this SAME chart. On a bounded calendar strip
this invertible chart changes a positive Euclidean separation only
by a fixed factor. Suppose the opposite active supports have a
uniform gap d_*>0 there. JFD/NCF supplies this for the native caps
at fixed H, independently of the classical approximation.

## 2. Independent future covariance and its continuity

Let beta_s=sigma/2 and let N be an independent Poisson measure with
intensity

    du m_c(da),   m_c(da)=C c a^(-1-beta_s)da.

For every predetermined terminal T define

    Gamma_t^T=int_(t,T) int min(a,A(T-u)^(1/beta_s))
                                      L_u L_u^T N(du,da).    (R1)

The cap depends on the mark's own time u and T, not on t or the
physical state. One common N can realize the whole terminal family.
It is independent of the physical Markov law constructed below.

CFC proves positive definiteness almost surely at every positive
age, all relevant inverse directional moments on positive-age
bands, and for each m>0

    E||Gamma_t^T||^m<=C_(A,c,m,S)(T-t)^(m/beta_s).             (R2)

Its scaled capped scalar variance even has all exponential moments.
The same two separated time intervals also give full inverse covariance
moments on positive-age bands. Indeed their retained scalar masses
S_1,S_2 satisfy, on a bounded calendar strip,

    Gamma_t^T >= c_S (T-t)^2 min(S_1,S_2) I.

To check this, average the inequality controlling a linear function
u_v-s u_x at two separated times; their separation is comparable to
T-t. CFC's retained truncated-stable masses have all negative moments.
Thus every fixed moment of ||(Gamma_t^T)^(-1)|| is finite, uniformly
on each positive-age band. No uniform bound at zero age is asserted.

For completeness the covariance law is continuous as (t,T) varies
away from T=t. Couple the parameters using the same N. On a fixed
bounded calendar strip all scalar summands are dominated by

    min(a,A S^(1/beta_s)),

whose integral against N over that strip is finite almost surely.
For a deterministic limiting pair t<T, N has no atom at its two
deterministic endpoints. The summands converge pointwise except
there, so dominated convergence for this finite weighted Poisson
measure gives Gamma_(t_n)^(T_n)->Gamma_t^T almost surely.
No differentiability in either endpoint is needed.

## 3. Average the functional before smoothing its positive part

At a fixed covariance use the actual JCL signed functional
F_R(Gamma;t,mu). Let

    Fbar_R(t,T;mu)=E_N F_R(Gamma_t^T;t,mu),
    Fhatbar_R=s(t)[Fbar_R+R(1+ell)M]-R(1+ell)M.               (R3)

For the optimizer take M=1. Expectations are over the independent
future covariance, with the entropy evaluated at each covariance
BEFORE it is averaged. This is not the entropy of the covariance-
mixed output density.

All total Euler tests and source first variations are bounded
uniformly over positive covariances and finite priors of fixed mass.
Consequently the exact prior first variation is

    Psihatbar=E_N Psihat_(Gamma_t^T),  Ahatbar=E_N Ahat_(Gamma_t^T). (R4)

This follows by bounded dominated differentiation of prior
interpolations. In particular, for a fixed one-sided smooth
positive-part approximation h_delta,

    d_mu h_delta(Fhatbar_R)
          =chi_delta(Fhatbar_R) E_N Psihat_(Gamma_t^T).       (R5)

The multiplier chi_delta is OUTSIDE the covariance expectation.
Replacing it by E chi_delta(Fhat_R(Gamma)) would define another
functional and is not done here.

For weakly convergent priors and convergent positive-age parameters,
the coupled covariances converge almost surely to a positive
covariance. The deterministic SLO/TIO Gaussian continuity argument
then applies samplewise. The uniform test/functional bounds permit
dominated convergence. Hence Fhatbar and Ahatbar are jointly
continuous, locally in sources/marks, with weak topology on priors.
A uniform lower eigenvalue of every covariance realization is NOT
assumed. Inverse moments are needed for subsequent generator
bounds, not for this bounded continuity argument.

## 4. A uniform all-prior negative diagonal strip

JFD's actual-field trial classifier gives at each covariance

    Fhat_R(Gamma;t,mu)
       <=s C_B M P(|N_Gamma|>=d_*/2)
         -s(R-sqrt(ell))int(1-exp(-beta_h D))dmu
         -R(1+ell)(1-s)M.                                   (R6)

For any m>0, the conditional Gaussian tail is at most
C_(d,m) d_*^(-2m)||Gamma||^m. Thus R2 gives

    E P(|N_(Gamma_t^T)|>=d_*/2)
           <=C_(m,d_*,A,c,S)(T-t)^(m/beta_s).                 (R7)

The bound is uniform over EVERY prior. Also
b(t)>=2eta(S-T_1)>0 on the terminal strip. The last coefficient
in R6 therefore has a fixed positive lower bound at this stage
and H. It follows that some epsilon_*,c_*>0 satisfy

    Fhatbar_R(t,T;mu)<=-c_* whenever 0<T-t<epsilon_*            (R8)

for EVERY probability prior. No structural lower bound on
epsilon_* as H or the stage changes is asserted. JFD gives more
native information, but the fixed-parameter negative strip alone
is sufficient here.

Choose h_delta smooth with h_delta=chi_delta=0 on (-infinity,0]
and 0<=chi_delta<=1. For ANY finite positive terminal measure Lambda
on [T_0,T_1], including atoms, and ANY finite gamma>=0, put

    Astar(t,Z,w;mu)
      =int_(T>t) (T-t)^(-gamma) chi_delta(Fhatbar_R(t,T;mu))
                                  E_N Ahat_(Gamma_t^T)(Z,w)
                                                           Lambda(dT). (R9)

The integrand is identically zero in the uniform strip R8.
Its remaining factors are bounded and jointly continuous on
positive-age bands. Thus Astar is globally bounded, even in w,
and jointly continuous on the full closed calendar strip.
Finite-measure dominated convergence handles terminal atoms.
This is the exact raw first-variation objective of the fixed
terminal functional int (T-t)^(-gamma)h_delta(Fhatbar_R)dLambda.

## 5. One actual source-feasible history

Apply SLO's bounded-continuous-objective theorem to Astar, using
the ORIGINAL caps and original feasible rows. It produces one
deterministic Borel even row q and its genuine conservative
original-calendar Markov law mu_t, optimizing R9 on its actual
occupation. The law is fixed once for the entire terminal family.

The independent Poisson field N can then be placed on a product
probability space with that law. Its distribution was already
used in the deterministic objective; the physical feedback does
not inspect a realized future covariance or future physical noise.

On the same actual law the shifted heights retain their favorable
source and full curvature ledgers. The full physical a-stable floor,
all receiving velocities and true terminal values remain present.
No killed or auxiliary-clock carrier has been substituted.

A positive averaged coarse entrance, when required, must be
checked on these actual shifted priors. CFC's coarse covariance law
has positive probability on a compact positive covariance band;
the usual fixed native two-anchor coarse entrance and sufficiently
small scaled buffer give that positive entrance. This paragraph
does not assert such positivity for arbitrary initial priors.

## 6. The matching capped copy is paid by the completed floor

In this section C_a, P_1 and N are computed from the SHIFTED features
ghat_i=s(t)g_i throughout. Equivalently every unshifted completed-floor,
passive and covariance-addition term is multiplied by s(t); the
covariance generator holds calendar time fixed. At a fixed positive
covariance and the same source fields/prior, NFR gives

    C_a(Gamma)>=kappa_R a P_1(Gamma),                         (R10)

where C_a is the actual source-completed constant-floor collision
and P_1 its frozen-feature passive decision current.

The covariance addition from one capped boundary variance mark
is N(Gamma+b_T(t,u)L_tL_t^T)-N(Gamma), with
0<=b_T(t,u)<=u. N is nondecreasing under positive covariance
addition. Its old-decision trial estimate, integrated against the
stable variance measure, gives

    B_(c,A) N(Gamma)<=c P_1(Gamma),  c=kappa_R a.              (R11)

The future-removal derivative for R1 is exactly -B_(c,A), because
its cap was attached to each mark's own time. Combining R10--11,

    C_a(Gamma)-B_(c,A)N(Gamma)>=0.                            (R12)

Only N depends on covariance; the JCL baseline and fixed gray term
do not. Thus R12 is the matching copy comparison for the ACTUAL
source-completed shifted JCL floor. It is not a passive-label
replacement.

The inequality can be averaged over the same independent Gamma
law. On any positive-age compact interval, CFC's inverse directional
moments and the bounded Gaussian backprojection derivatives make
the classical full stable current finite in expectation. One may
first perform the calculation on finite mark/variance truncations,
then pass through their nonnegative Bregman/copy representations.
For the objective R9 its multiplier is nonnegative and independent
of the covariance realization at fixed prior, so it preserves R12.
The uniform zero diagonal strip keeps the weighted objective away
from a singular terminal differentiation region.

This identifies and pays the matching constant-floor copy term.
It does not assert that the REST of the entropy derivative is
nonnegative.

## 7. The remaining obligation

For q=a+r, the r-weighted linear decision increment does not obey
the unweighted Euler cancellation. NCA/NLR and NDS describe the
actual selected-repair issue; the full source/material history
must remain attached to the same law. Nothing in R12 estimates
that excess contribution or turns it into a relative bound for
Fhatbar_R on its positive set.

The established interface now consists of ONE actual history,
an independent revealed capped future observer, the exact averaged
first variation, a uniform all-prior negative fine strip, and the
matching completed-floor/copy cancellation. A closing argument
still needs the native-history estimate for the selected excess
current. No complete resolution or new target coefficient class
is claimed.

This note was preserved through the GitHub blob API during the
observed local execution-environment outage. No local save or
branch update is claimed.

Revision note: predecessor c823cedaf9c3dff1d6cdd5bd3af27edca2bcfb0c
is preserved verbatim. The present revision corrects two descriptive
antecedent filenames and explicitly records the full inverse-covariance
consequence of CFC's two-interval estimate; the construction is unchanged.

Final notation clarification: section 6 uses shifted features consistently
in C_a, P_1 and N; predecessor d8dce8d45ac537d34d074453e597990643776b9a
is preserved. This changes no inequality or construction.
