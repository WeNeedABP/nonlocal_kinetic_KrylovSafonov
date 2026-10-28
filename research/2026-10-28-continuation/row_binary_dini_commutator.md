# A binary-label commutator paid by actual Dini uncertainty

Date: 2026-10-28. Author: `/root/row_budget`, developing `/root`'s proposed
binary covariance mechanism. Status: complete auxiliary candidate;
independent audit requested. The Dini input is LDB/LNE, itself obtained
from SCL's all-subcouplings logarithmic separation. This does not claim
closure of the unrestricted Holder target.

## BDC1. Actual laws, triangular observation and the Dini input

Let (X_t,V_t,I) be an actual conservative kinetic law, X'=V, with an
immutable F_0-measurable binary tag I, even predictable multiplier
k_t(w) in [lambda,Lambda], no continuous velocity martingale and zero
symmetric-truncation drift. Reversing transport changes the shear sign
below and changes no estimate. We allow actual killing at a stopping
time tau. The unnormalized alive tagged phase measures are

    mu_i(t,dz)=P(I=i,Z_t in dz,t<tau), mu=mu_0+mu_1.

Their forward equations have the actual compensated jump terms and a
positive tagged exit measure kappa_i(dt,dz). In particular
kappa_0+kappa_1 has total mass at most one. At a jump exit the sink is
located at the ACTUAL post-jump phase Z_tau; it is not an artificial
boundary trace. There is no conditioning on future survival.

Use precisely SE's triangular convolution S_h with c=lambda/2,

    Phi_h(xi,eta)=c integral_0^h(1-r/h) psi_r(xi,eta) dr,
    psi_r=c_(d,sigma)|eta-r xi|^sigma,
    M_h=(c/h) integral_0^h A_r dr,
    B_h=(c/h^2) integral_0^h r A_r dr.               (BDC1.1)

Thus partial_h S_h=B_h S_h and M_h-B_h is a positive symmetric jump
generator. Define

    p_h=S_h mu, q_h=S_h mu_1, b_h=q_h/p_h,
    D_h(t)=integral p_h b_h(1-b_h) dz.              (BDC1.2)

Set b_h=0 if the alive mass is zero. Always 0<=D_h<=1/4.
The observation is exactly O_h=Z+Y_h with independent additive noise;
there is NO unobserved latent hV drift in its spatial coordinate.

Assume the alive tagged spatial measures have the all-subcouplings
logarithmic bound LDB1.1. Then

    K_D:=integral_0^T integral_0^1 D_h(t) dh/h dt < infinity. (BDC1.3)

Here is the precise transfer from LDB/LNE. The spatial marginal of Y_h
has exponent C h^(sigma+1)|xi|^sigma, hence is an isotropic sigma-stable
variable at spatial scale a_* h^(1+1/sigma). Its logarithmic moment is
finite: for any beta in (0,min(1,sigma)), E|Y_1^x|^beta<infinity implies
E log(1+|Y_1^x|)<infinity. LNE applies to this noise, and the scale change
r=h^(1+1/sigma) only multiplies dr/r by a fixed factor. Observing also
the noisy velocity can only DECREASE binary posterior variance, so the
full-phase D_h is bounded by that spatial-only uncertainty. This proves
BDC1.3. A fixed multiplicative noise scale a_* is incorporated into the
noise variable, not an unproved comparison of noise tails.

For SCL's original W(V)-weighted occupations, kill at the actual first
exit from |V|<B (and optionally a position box), with an initial law
supported inside. The alive unweighted tagged occupations are dominated
by (1+B)^(d+sigma) times those weighted occupations. LDB4 therefore
supplies exactly the preceding hypothesis. The physical equation is
preserved with the positive exit sink just described. Future path
restriction is not substituted into a generator identity.

## BDC2. A second relative score bound for the SAME smoother

AE4.2's constant-reference logarithmic gradient estimate applies also
when the triangular exponent's coefficient c is replaced by c/2. Let
g_h^(1/2) be the density with exponent Phi_h/2. Then

    |partial_(v_j) g_h^(1/2)| <= C h^(-1/sigma) g_h^(1/2).

Since g_h=g_h^(1/2)*g_h^(1/2), differentiate one factor in each velocity
coordinate to obtain

    |partial_(v_i v_j) g_h| <= C h^(-2/sigma) g_h.   (BDC2.1)

All differentiations hold in L1 as well as classically, by SE's kernel
facts. The first relative derivative bound for g_h follows likewise.
Convolution with any finite nonnegative measure preserves these bounds.
Apply them to p_h and q_h and differentiate q_h/p_h. Since 0<=q_h<=p_h,

    |D_v b_h|<=C h^(-1/sigma),
    |D_v^2 b_h|<=C h^(-2/sigma).                   (BDC2.2)

No density, entropy or regularity of the unsmoothed phase measure is
used. For delta_w^2 b=b(z+(0,w))+b(z-(0,w))-2b(z),

    |delta_w^2 b_h|<=C min(1,|w|^2 h^(-2/sigma)).  (BDC2.3)

Splitting the stable radial integral at h^(1/sigma) gives exactly

    integral min(1,|w|^2 h^(-2/sigma)) nu(dw)=C/h.  (BDC2.4)

The two-half convolution is necessary here: a first-score estimate is
not silently differentiated to obtain a second-score estimate.

## BDC3. Binary covariance and its absolute commutator payment

At fixed physical time and positive alive mass, condition the actual
coefficient on the same triangular observation O_h=z. Write

    a_h(z,w)=E[k_t(w)-c | O_h=z, alive],
    e_h(z,w)=E[I(k_t(w)-c) | O_h=z, alive]-b_h a_h.

These expressions are equivalently ratios of convolutions of the actual
coefficient-weighted measures, and so need no Markov representation.
The coefficient may depend on the entire past and on I. It is still
increment-even after conditional averaging. Let k_(i,h) be its conditional
mean given I=i and O_h; arbitrary values are allowed on a zero-posterior
branch. Exact binary conditioning gives

    e_h(z,w)=b_h(z)(1-b_h(z))[k_(1,h)(z,w)-k_(0,h)(z,w)],
    |e_h(z,w)| <= (Lambda-lambda)b_h(z)(1-b_h(z)). (BDC3.1)

In particular the subtraction c cancels from the covariance. Define

    E_h(t)=integral p_h(z)e_h(z,w)delta_w^2 b_h(z) dz nu(dw).

The evenness in w permits this centered expression without an absolute
first-increment integral. BDC2.3--4 and BDC3.1 prove the ACTUAL estimate

    |E_h(t)| <= C(d,sigma,lambda,Lambda) D_h(t)/h.  (BDC3.2)

Consequently E_h is absolutely integrable over physical time and all
0<h<1, and

    integral_0^T integral_0^H |E_h(t)| dh dt ->0 as H down to 0. (BDC3.3)

The last claim is absolute continuity of the one finite integral K_D;
no uniform tail rate across different laws is inferred.

## BDC4. Exact uncertainty balance, including actual killing

For a symmetric translation-invariant jump generator J, use SE's

    F_J(p,b)=integral p(z)|b(z+ell)-b(z)|^2 dz nu_J(dell).

Define the nonnegative actual vertical dissipation

    F_(a,h)=integral p_h(z)a_h(z,w)
                    |b_h(z+(0,w))-b_h(z)|^2 dz nu(dw).

Here a_h>=lambda/2. The triangular commutator gives, before killing,

    T p_h=(1/2) integral delta_w^2[p_h a_h(.,w)] nu(dw)+M_h p_h,
    T q_h=(1/2) integral delta_w^2[p_h b_h a_h+p_h e_h] nu(dw)+M_h q_h.

Using the bounded-gradient perspective derivative
R_h=integral q_h^2/p_h and integration against the symmetric increments,

    partial_t R_h = -F_(a,h)-F_(M_h)(p_h,b_h)+E_h.  (BDC4.1)

For example the actual main term is
integral p_h a_h[2b_h A_w b_h-A_w(b_h^2)], which is exactly minus the
stated one-sided square-increment integral after w integration. No
source--receiver symmetry of a_h is used. The e_h term is precisely
BDC3's centered covariance term, with no missing factor of two.

Since the alive label-one mass is constant between exits and
partial_h R_h=-F_(B_h), uncertainty obeys, as a measure identity,

    (partial_t-partial_h)D_h
       = F_(a,h)+F_(M_h-B_h)(p_h,b_h)-E_h-K_h.      (BDC4.2)

Here K_h is a nonnegative killing-loss measure with

    0<=K_h(dt)<=kappa_0(dt,all)+kappa_1(dt,all).     (BDC4.3)

For a continuous sink its density is the integral of (i-b_h(z))^2
against the exit measure convolved by g_h. At a killing atom, integrate
the same expression while linearly removing the killed tagged measure;
the posterior in that formula varies along the removal. It remains
between zero and one, proving both positivity and the upper bound.
This is also the elementary fact that deleting labeled mass decreases
the unnormalized Bayes squared-error risk. It handles deterministic
atoms without falsely differentiating across a jump using one posterior.

For fixed h>0, BDC2 bounds the square increments and centered terms by
integrable stable weights. The smoothed right sides are L1 functions
plus the finite sink measure. SE's characteristics argument and the
Lipschitz perspective chain rule therefore justify BDC4.1--2; one may
first use q^2/(p+epsilon), then pass to zero. The shear transport term
cancels in the space integral exactly as in SE; a first velocity moment
is not required. These identities refer to unnormalized alive measures.

## BDC5. A vanishing microscopic posterior-energy bound

Suppose in addition I is a function of (t,Z_t) for dt times alive-law
almost every point, as it is for LSP's spatial tag. Then
D_h(t)->0 for almost every t as h down to zero. This approximate-identity
trace follows by approximating the bounded measurable tag by continuous
functions in L2 of the fixed-time phase measure; it does not require a
phase density. Bounded convergence also gives integral_0^T D_h(t)dt->0.

Integrate BDC4.2 over t in [0,T] and h in [epsilon,H]. The lower h-edge
contributes +integral D_epsilon(t)dt, and the upper edge contributes
-integral D_H(t)dt. Drop the latter and the nonpositive initial-time
term, bound the terminal-time integral by H/4, and let epsilon decrease
to zero. BDC3.2--3 and the killing bound give

    integral_0^T integral_0^H
       [ F_(a,h)+F_(M_h-B_h)(p_h,b_h) ] dh dt
       <= H/4 + C integral_0^T integral_0^H D_h(t) dh/h dt
                                        + H kappa(total).   (BDC5.1)

Its right side tends to zero as H decreases to zero. In particular
both nonnegative posterior energies are integrable across ALL smoothing
scales. Their microscopic tails vanish. The estimate is valid for the
original unrestricted increment-dependent coefficient along this actual
law; it imposes no Hilbert/radial approximation of k.

If the tag is only approximately a phase function, the same argument
retains the extra term integral_0^T E[Var(I|t,Z_t),alive]dt. No zero-trace
claim is made for such a finite approximation.

## BDC6. Supported gain and exact remaining obstruction

SCL plus LDB/LNE now pays the binary-label coefficient commutator for
the SAME triangular smoother at arbitrarily small h, after actual
bounded-velocity killing. This gives BDC5's finite and vanishing-tail
posterior dissipation for arbitrary even stable coefficients. It avoids
the impossible uniform raw radial-factor approximation addressed by HCO,
DHO and MCI.

It does NOT establish a phase occupation entropy bound: that would
involve posterior labels of the coefficient itself at every radius,
not just this one binary I. It also does not make the total covariance
error small at a fixed macroscopic smoothing horizon. Its absolute
microtail vanishes for each law, without a structural uniform tail rate.

Finally ARE3--5's mixed/revealed boundary cancellation still applies.
A finite current or a controlled trace does not remove that signed
reveal boundary. BDC5 alone is therefore not a contradiction to the
nontrivial spatial tag. A further implication turning this actual
posterior-energy control into communication, a signed reveal-current
bound, or exclusion of a spatial label carrier remains to be proved.

Dependencies: scalar_entropy.md SE4--SE9 and SE12; angular_entropy.md
AE4.2 and its checked constant-reference first-score theorem;
rank_log_transport_dini_label_blur.md (LDB);
rank_log_transport_dini_noise_extension.md (LNE); SCL2;
actual_branch_reveal_entropy_cancellation_20261026b.md ARE3--5.
