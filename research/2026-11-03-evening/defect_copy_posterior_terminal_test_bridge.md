# A spatial copy posterior is a legal terminal test for the signed comparison

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary bridge; independent reconstruction requested.
Abbreviation: CPT. This spatializes the terminal readout while retaining
the exact original law. It does not prove a projected common evolution
or bound the remaining signed defect.

## CPT1. ERC's terminal test need not be the original terminal color

In ERC, retain the original globally clipped field c, initial label I,
`O(alpha)` initial/terminal fidelity and continuous BV source, and the
original `O(alpha)` receiving energy. Let `0<=F<=1` be ANY deterministic
terminal function with a structural global kinetic alpha modulus, and
let `u_F=P^a_(.,tau)F`, with a constant isotropic additive reference a.
The terminal time tau can lie anywhere in a fixed compact interval
`0<t_*<=tau<=T`.

ERC2's entire absolute mixed-work proof uses only this terminal modulus
and boundedness. Its product identity also does not require `F=c_tau`:
the true terminal boundary is

    E_i[(i-c(tau,Z_tau)) F(Z_tau)],

whose magnitude is at most the original terminal wrong-color error.
The other boundary and the continuous source are unchanged. Therefore
the SAME all-order bound holds uniformly in this class of terminal tests:

\[
 \left|E_i\int_0^\tau(i-c)
                  (L_{k_i}-L_a)u_F\,dt\right|
       \le C(\alpha\log(e/\alpha))^{(2-\sigma)/4}.      \tag{CPT1}
\]

Likewise, the exact decomposition and error estimate EMR19 require
only a bounded alpha-Holder terminal F. They do not use `F=c_tau` in
either the coarse-color payment or fine-test estimate. For `sigma<1`
they give

\[
 |d_i(F)-\mathcal R_i(F)|
    \le C\alpha^{2(1-\sigma)/(4-\sigma)}
               \log(e/\alpha)^{(2-\sigma)/(4-\sigma)},  \tag{CPT2}
\]

where `d_i(F)=E_i F(Z_tau)-E_(Q_i^a)F(Z_tau)` and the full-horizon
coarse residual is EMR18 with `u_F-c` and remaining age `tau-t`.
For fixed tau in `[t_*,T]`, the exact age integrals differ only by
bounded factors `tau^(alpha/2)`. The original c is common to all
tests; its source or law is not reselected.

## CPT2. A bounded smooth spatial readout with an exact risk identity

At one physical time t, let mu_t be the SAME positive weighted alive
population used in EBC:

    dmu_t(I,X,V)=H_t w(V_t) W_eta(t) dP,
    w(v)=(1+|v|^2)^(-1),

with `W_0=1` in the ordinary case or the fixed positive BCM mixture
`W_eta=1-eta+eta Z_eta`, `0<eta<=1/2`. Its genuine stop and physical
source clock are fixed independently of the following spatial copy.
Alive velocity is bounded by R_*.

Let g_ell be the symmetric isotropic stable spatial copy, with
`|grad log g_ell|<=C/ell`. Write

\[
 p_i(t,y)=\int 1_{\{I=i\}}g_\ell(y-X)d\mu_t,
 \quad p=p_0+p_1,\quad b=p_1/p,
 \quad R(t,\ell)=\int p\,b(1-b)dy.
\]

At zero density put b=0. Define the BACK-SMOOTHED posterior

\[
             F_{t,\ell}(x)=\int g_\ell(y-x)b(t,y)dy.    \tag{CPT3}
\]

It is deterministic, between zero and one, and smooth in x at every
fixed positive ell. This extra convolution is material: directly
evaluating the noisy posterior b at the unobserved position X does
not itself have the Bayes-risk identity below.

For binary I, absolute prediction error is linear in the value of a
predictor in `[0,1]`. Fubini therefore gives the EXACT identity

\[
\begin{split}
 \int |F_{t,\ell}(X)-I|d\mu_t
 &=\int[p_0(t,y)b(t,y)+p_1(t,y)(1-b(t,y))]dy\\
 &=2R(t,\ell).                                        \tag{CPT4}
\end{split}
\]

No receiver, source value, or original future is changed. The
convolution in CPT3 only constructs a deterministic terminal test.

On the alive event, the weight is bounded below by
`(1-eta)/(1+R_*^2)`. Hence the ordinary CONSERVATIVE original law obeys

\[
 E|F_{t,\ell}(X_t)-I|
       \le C_{R_*}R(t,\ell)+P(\tau_{\rm stop}\le t).
                                                               \tag{CPT5}
\]

This conversion uses the actual positive lower ordinary component
of the BCM mixture, not independence of its moving age weight.
The true dead population is paid by its probability; it is not made
to survive or assigned an artificial terminal value.

## CPT3. The sharp-family copy floor gives the required uniform modulus

The stable score or the L1 gradient bound on the copy kernel gives

\[
        \|F_{t,\ell}\|_\infty\le1,
        \operatorname{Lip}_x(F_{t,\ell})\le C/\ell.
                                                               \tag{CPT6}
\]

For `eta_alpha=alpha/(1+sigma)`, interpolate the two elementary
increment bounds:

\[
 |F_{t,\ell}(x)-F_{t,\ell}(y)|
 \le\min\{1,(C/\ell)|x-y|\}
 \le(C/\ell)^{\eta_\alpha}|x-y|^{\eta_\alpha}.
                                                               \tag{CPT7}
\]

Whenever `alpha log(1/ell)<=c_*`, its coefficient is bounded
independently of alpha and of the selected copy band. As a function
of full phase independent of v, F therefore has a structural global
kinetic alpha modulus. In particular every EBC band with
`s_(2N)<=c_*/alpha` is admissible for CPT1--2. No output-density
lower bound or derivative of the original profile was used.

## CPT4. A deterministic physical terminal time with both color errors paid

Suppose BAT/EBC supply on a fixed physical interval J=`[t_*,T]`

\[
              \int_J R(t,\ell)dt\le r_\alpha,
                   \qquad r_\alpha\longrightarrow0.   \tag{CPT8}
\]

The normalized deep band, for example, has
`r_alpha<=C alpha log(1/alpha)/log log(1/alpha)` when its positive
mixture mass is chosen no larger than that amount.
There exists a DETERMINISTIC tau in J such that
`R(tau,ell)<=2r_alpha/|J|`. Select it from this deterministic good
set of the law; this is not conditioning physical paths on a future
success event. Let `F=F_(tau,ell)`.

For balanced initial colors, or for any two color probabilities
bounded below by a fixed constant, CPT5 gives

\[
 E_0F(X_\tau)+E_1[1-F(X_\tau)]
                  \le C_{R_*,J}r_\alpha+C p_d,
 \qquad p_d=P(\tau_{\rm stop}\le T).                  \tag{CPT9}
\]

The stop can first be chosen so that p_d is as small a fixed structural
number as needed. Its resulting R_* and trace constants are then fixed
before alpha decreases. No unproved uniformity in a growing stop radius
is required. This construction selects only risk and terminal-test
properties; it does not assert that EBC's two separate covariance-good
sets overlap at tau or that every selected band has a new lower work.

## CPT5. The additive continuation is now exactly spatial stable smoothing

Use the same normalization `L exp(i xi.z)=-c_(d,sigma)|xi|^sigma
exp(i xi.z)` for the isotropic spatial and velocity stable generators.
With `h=tau-t`, the reference continuation has the exact formula

\[
 u_F(t,x,v)=P^x_{a h^{1+\sigma}/(1+\sigma)}F(x+h v).
                                                               \tag{CPT10}
\]

The two additive spatial terminal laws have a common submeasure of
mass `m_*>0`, uniformly for tau in J and for the fixed compact
two-anchor initialization. Indeed their deterministic free-flight
centers lie in a fixed compact, and their nondegenerate isotropic
stable spatial density has a positive continuous lower bound on
one fixed output ball, uniformly in this positive time range.
Mixtures over the two initial laws preserve that same lower measure.
This is a spatial-reference fact and uses no original-law density.

The exact PGC comparison therefore yields

\[
 m_*\le d_1(F)-d_0(F)+C_{R_*,J}r_\alpha+C p_d.         \tag{CPT11}
\]

For sigma<1, CPT2 makes its signed defect equal, up to its vanishing
explicit error, to the full-horizon coarse continuation-error contrast
with the now SPATIAL terminal readout. For every sigma<2, CPT1
permits the same retained-label-to-c replacement as ERC10. Thus the
smoothed posterior can be used in those exact comparisons without
losing its original-law fidelity or its terminal admissibility.

## CPT6. Exact projected process and the hidden-phase limitation

For this one fixed deterministic terminal tau define

\[
 Y_t=X_t+(\tau-t)V_t,\qquad
 q(t)=\int_0^t(\tau-s)^\sigma ds,
 \qquad S=q(\tau)={\tau^{1+\sigma}\over1+\sigma}.
\]

The transport terms cancel exactly in dY. A physical velocity jump w
at time t produces the true jump `j=(tau-t)w` of Y. Its transformed
compensator, before the deterministic clock change, is

    (tau-t)^sigma k_t(j/(tau-t)) |j|^(-d-sigma)dj dt.

Consequently the q-time process has the predictable even row

\[
 \widehat k_q(j)=k_{t(q)}(j/(\tau-t(q))),\qquad
                       \lambda\le\widehat k\le\Lambda. \tag{CPT12}
\]

Its symmetric-truncation drift is zero. Changing the truncation radius
under this deterministic rescaling adds no drift, by evenness on
the intervening annulus. No finite first moment of the large jumps
is presumed when sigma<=1, so this statement is about the semimartingale
characteristics rather than an unsupported integrable-martingale claim.
At the endpoint `Y_tau=X_tau`.

The full signed comparison becomes the nondegenerate projected identity

\[
 d_i(F)=E_i\int_0^S
       (L_{\widehat k_i(q)}-aL)
          P^x_{a(S-q)}F(Y_q)dq.                        \tag{CPT13}
\]

All the dynamics and the same terminal time are retained. However,
`widehat k_q` may read the entire original phase history, including
information absent from the projected Y. Even the exact common full-phase
Markov replacement EPM does not make this projected process Markov
relative to that larger history. Conditional rows after separating the
two initial labels must not be identified solely because their projected
coordinates agree. Thus a nondegenerate common-coefficient comparison
cannot be inserted into CPT13 without a new argument.

The projection is an exact algebraic simplification of the terminal
test, not an occupation transfer. A potential next step is to control
the amount of retained color information that the hidden phase can
encode into this one projected endpoint over a positive measure of
physical terminal times. The existing two-control shrinking-slab
construction shows why separate stable bounds alone are insufficient.
No such control or unrestricted Holder conclusion is asserted here.

Sources: ERC (`3c65c685dbe01af88bb7e1f2a88f34154569e7af`) and EMR
(`badd6e46f0e7380cf14d952d7efcbc87311aee0f`) for the original-law
signed interfaces; EBC (`61b31433e7800140ac7f33a816fd1958e05a37e8`),
BAT, HMI and SMP for the exact same-population copy inputs; EPM
`../2026-11-02-evening/physical_exact_profile_extreme_selection.md`
(`2fd20078ff6731c29ad0317dff66f41bcafe94cc`) for the scope of the
common full-phase evolution; TSG
`../2026-11-03-window/communication_two_control_shrinking_occupation_segregation.md`
(`8d2b5ba1c91256979af3eaecb508d5d3cb00a095`) for the explicitly
different-control limitation. CPT1--13 are reconstructed above.
