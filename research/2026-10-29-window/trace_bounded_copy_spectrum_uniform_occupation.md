# A dilation-uniform spatial occupation theorem for bounded-copy Fourier kernels

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law theorem, author reconstructed; independent audit
requested. The classical Holder implication is deliberately a separate
interface. The unrestricted target is not resolved here.

Sources read in full and used at their exact scope:

* SSL, `trace_sparse_spatial_spectrum_l2_occupation.md`,
  `2ce2af72ccc25d52b785d25f0bb48de3905348af`;
  independent audit `binary_sparse_spectrum_occupation_audit.md`,
  `bd0b9d5a24a25acfbef5687da80498fedf39fb6c`.
* CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`.
* GFD, `../2026-10-28-continuation/general_closure_spacetime_fourier_decay.md`,
  `efcc403996c11ec64ed7254e4ba93ea088fe686f`, especially GFD4.
  Its positive exponent gamma imports that source's quantitative
  projection-concentration premise. This note does not re-audit it.

## BCS1. The coefficient class and the theorem

Fix d=1, 0<sigma<2, a0>epsilon>0, and a positive integer D.
Write nu(dw)=|w|^(-1-sigma)dw and

    int (1-cos(eta w))nu(dw)=c_sigma |eta|^sigma.

For an odd integer B let ell_B(k) be the sum of the absolute balanced
base-B digits of the integer k. SSL2 proves that this is exactly the
minimum number of signed powers 1,B,B^2,... summing to k.

Choose one kappa>0. For each (t,w), let Gamma_(t,w) be a finite complex
Borel measure on R^2, measurably depending on (t,w), satisfying

    ||Gamma_(t,w)||_TV<=epsilon,                          (BCS1.1)
    Gamma_(t,-w)=Gamma_(t,w),
    Gamma_(t,w)(-A)=conjugate(Gamma_(t,w)(A)),
    supp Gamma_(t,w) subset
       {(kappa k,m): k in Z, ell_B(k)<=D, m in R}.        (BCS1.2)

The measurability convention is that integration against every bounded
Borel function of (t,w,n,m) is measurable. In particular the variation
measures and their Radon--Nikodym unit phases can be chosen as measurable
kernels; alternatively all absolute expansions below can be formulated
directly by successive integrations of the variation kernels.

Define the real increment-even coefficient

    k(t,x,v,w)=a0+int exp(i(nx+mv))Gamma_(t,w)(dn dm).    (BCS1.3)

Then a0-epsilon<=k<=a0+epsilon. No radial shell separation is imposed.
The Fourier measure, its velocity frequencies and its spatial-frequency
weights may depend arbitrarily and measurably on time and on the mark.
In particular different mark scales can be active simultaneously.

There is a sufficiently large finite odd B, depending only on
(sigma,a0,epsilon,D) and the GFD exponent for bounds a0+-epsilon,
with the following property. From every initial phase probability
at time zero, BCS1.3 has a unique conservative actual kinetic law, and
its spatial occupation has a real density rho with

    int_J int_R rho(t,x)^2 dx dt<=C_J                    (BCS1.4)

for each closed buffered interval J=[a,b] subset (0,T).
The bound is uniform over kappa>0, all the displayed Fourier data,
and the initial probability. More strongly its real spatial Fourier
tails are uniform over this entire class:

    lim_(R->infinity) sup int_J int_(|xi|>R)
                  |E exp(i xi X_t)|^2 dxi dt=0.         (BCS1.5)

The supremum includes kappa and the initial law. No moment is needed
for BCS1.4--5. Uniform moment assumptions will be useful only for
compactness in physical space and time in a subsequent note.

## BCS2. The Fourier identity and its absolute killed-word expansion

Use f(t,xi,eta)=E exp(i(xi X_t+eta V_t)). For terminal real
(xi,eta) and s<=t set eta_s=eta+(t-s)xi and

    P(s,t)=exp[-a0 c_sigma int_s^t |eta_r|^sigma dr].

The same free backward plane-wave test as CFU2 cancels transport
before expectation. Centering the increment-even collision gives

    f(t,xi,eta)=P(0,t)f0(xi,eta+t xi)-(Tf)(t,xi,eta),
    Tf=int_0^t P(s,t) int nu(dw)(1-cos(eta_s w))
                int f(s,xi+n,eta_s+m)Gamma_(s,w)(dn dm)ds. (BCS2.1)

All these integrals are absolutely bounded by

    epsilon ||f||_infinity int_0^t
                    P(s,t)c_sigma |eta_s|^sigma ds
       <=q ||f||_infinity,       q=epsilon/a0<1.          (BCS2.2)

Thus every actual law has the same characteristic, given by the
uniformly convergent Neumann series. The free test is localized
before expectation and its remaining drift has the displayed
integrable bound; no velocity mean is assumed.

For bounds on its absolute value use the variation kernel in BCS2.1.
At backward time s and frequency (xi,eta), the shift intensity on
(w,n,m) is

    (1-cos(eta w))nu(dw)|Gamma_(s,w)|(dn dm),

and the remaining part of total hazard a0 c_sigma |eta|^sigma kills.
An accepted mark (n,m) shifts (xi,eta) to (xi+n,eta+m), in
accordance with the positive-exponential convention in BCS2.1.
Its total accepted intensity is at most epsilon c_sigma |eta|^sigma.
At each event the conditional acceptance probability is at most q.
Consequently the number of accepted shifts before death or the
initial time has geometric tail q^r. Each state has finite total
rate. The process exists by successive affine flights and hazard
sampling, with almost surely only finitely many accepted shifts.
The complex unit phases of Gamma and the Neumann signs multiply
the payoff; their absolute values are at most one. This is enough
for every estimate below. Fourier coefficients need not be positive.

## BCS3. Actual existence and uniqueness at this measurable scope

Here are details so BCS1 does not silently assume an actual law.
Let Gamma^N be Gamma restricted to the symmetric set

    1/N<|w|<N,       |n|+|m|<=N.

It retains BCS1.1--2. The resulting coefficient k^N equals a0 off
the indicated mark band. On that band split its jump intensity into
the deterministic nonnegative baseline a0-epsilon and the residual
epsilon+int exp(i(nx+mv))Gamma^N, between zero and 2epsilon.
Off the band use baseline a0. The baseline is a fixed even Levy
measure. The residual has finite total proposal rate, so interlacing
its free kinetic Levy paths with proposal jumps, accepted with the
displayed Borel probability, constructs a conservative law uniquely.
No state derivative of an acceptance decision is required.

For a compact smooth test phi, the centered collision increment is
bounded by C_phi(1 wedge w^2), uniformly in phase. Hence

    sup_z |(L^N_t-L_t)phi(z)|<=e_N(t),
    int_0^T e_N(t)dt ->0,                               (BCS3.1)

by dominated convergence in (t,w) and monotone truncation of the
finite Fourier measures. At each fixed t, L_t phi is continuous
in phase: the Fourier transform of each finite measure is continuous,
and the same (1 wedge w^2)nu domination passes this through the mark
integral. It is bounded and Borel in t. The transport term for compact
phi is bounded continuous in phase.

Uniform stable upper bounds give compact containment and tightness
of these laws on C(position) times D(velocity). For example, for
0<beta<min(1,sigma), cutting marks at h^(1/sigma), applying the
quadratic martingale maximal bound to smaller marks and the beta
sum bound to larger marks gives, conditionally after any stopping
time on a horizon h<=1,

    E sup_(u<=h)|V_(tau+u)-V_tau|^beta <=C h^(beta/sigma).

Evenness cancels the truncated drift. This proves the needed Aldous
bound and compact containment, first from a compact initial family
and then from any initial probability by initial-law truncation.
Position is the time integral of velocity. Uniform bounds also
exclude fixed-time jump atoms.

Under a Skorokhod subsequence, phase paths converge at almost every
time. The phase continuity of L_t phi for each t, its boundedness,
and BCS3.1 pass the smooth-test martingale identity by dominated
convergence. Thus the limit solves the stated actual generator.
The usual centered-coordinate jump tests identify its compensator
k(t,X_(t-),V_(t-),w)nu(dw)dt and no additional diffusion term;
the latter also follows directly from the uniform small-mark
quadratic budget C delta^(2-sigma)->0. Transport remains X'=V.

BCS2 makes all one-time marginals unique. Conditional future laws
at deterministic times solve this same martingale problem from
the observed state, by disintegrating a countable smooth-test core.
Repeating the one-time uniqueness then fixes all finite-dimensional
distributions and the path law, exactly as in CFU5. Finite truncation
kernels are Borel; their pointwise weak limits supply Borel transition
kernels. The same compactness argument from convergent initial states
proves their weak continuity in the initial state. No uniqueness of
a general bounded measurable kinetic operator is being invoked.

## BCS4. Dilation normalization and the exact word bound

Write uniquely kappa=kappa0 B^a with a integer and 1<=kappa0<B.
For a spatial shift kappa k, expand k in its balanced digits, then
split according to whether the exponent a+l is negative or not.
The high part is kappa0 h, where h is an integer with ell_B(h)<=D.
The low part has absolute value at most

    kappa0 sum_(a+l<0)|d_l|B^(a+l)<=kappa0 D/B<=D.       (BCS4.1)

This split also works if there is no low part, or if the high part
vanishes. It never uses a frequency lower bound depending on kappa.
After any prefix of a word with r accepted shifts, its total high
part lies in

    A_(Dr)(kappa0)={kappa0 h: ell_B(h)<=Dr},

because ell_B is the exact subadditive word metric. Its total low
part has absolute value at most Dr. Thus EVERY intermediate spatial
frequency has modulus at least

    [dist(xi,A_(Dr)(kappa0))-Dr]_+.                     (BCS4.2)

This includes all repeated shifts, cancellations and carries. There
is no assumption that the highest shift is visited only once.

Reserve vartheta=(1-q)/2 of the free damping. The remaining hazard
(1-vartheta)a0 c_sigma |eta|^sigma is still above the accepted rate,
with conditional acceptance at most

    qbar=q/(1-vartheta)=2q/(1+q)<1.

For r accepted shifts over elapsed time L, the r+1 affine flights
have lengths summing to L. SSL3's elementary interval bound and
convexity of Delta^(1+sigma) imply, for L>=a>0,

    |f(L,xi,0)|<=sum_(r>=0) qbar^r
       exp{-c_a ([dist(xi,A_(Dr)(kappa0))-Dr]_+/(r+1))^sigma}.
                                                               (BCS4.3)

The reduced-hazard total weight of exactly r accepted shifts and
survival is at most qbar^r. This pays the entire uncountable family
of velocity-frequency choices and the mark-dependent mixing.

## BCS5. A uniform convolution envelope

Replace the distance exponential in BCS4.3 by the sum over its
candidate nearest lattice points kappa0 h, and use Tonelli. Such
a point enters A_(Dr) only if r>=ceil(ell_B(h)/D). Splitting qbar^r
into its two square-root factors gives the digit weight

    r_D^(ell_B(h)),       r_D=qbar^(1/(2D))<1.

The other factor gives the uniform residual estimate

    sum_(r>=0) sqrt(qbar)^r
        exp{-c ((u-Dr)_+/(r+1))^sigma}
       <=C_D exp[-c_D u^(sigma/(1+sigma))].             (BCS5.1)

For u large split at r=u/(2D). Above it the geometric tail is
exponentially small in u. Below it u-Dr>=u/2, and SSL4.1 applies.
The remaining bounded u are absorbed into C_D. Consequently

    |f(L,xi,0)|<=G_(kappa0)(xi),
    G_(kappa0)(xi)=C sum_(h in Z) r_D^(ell_B(h))
           exp[-c|xi-kappa0 h|^(sigma/(1+sigma))],       (BCS5.2)

uniformly in kappa>0 and L in [a,T]. The constants depend on D
and the fixed stable parameters, but not on the Fourier measure.
This is a bound on ALL real spatial frequencies.

## BCS6. Uniform L2 occupation and uniform Fourier tails

GFD4 supplies, for all these actual laws and the same structural
gamma>0,

    int_J |f(t,xi,0)|^2 dt<=C_J(1+|xi|)^(-gamma).

The geometric mean with |J|G_(kappa0)(xi)^2 gives

    int_J |f(t,xi,0)|^2 dt
       <=C_J(1+|xi|)^(-gamma/2)G_(kappa0)(xi).          (BCS6.1)

Since 1<=kappa0<B, integration of each translated stretched
exponential is at most C(1+|h|)^(-gamma/2). The total is bounded by

    C sum_(h in Z) r_D^(ell_B(h))(1+|h|)^(-gamma/2).

SSL5's exact balanced-digit count shows this converges if

    B^(gamma/2)>S_B(r_D),
    S_B(r_D)=sum_(d=-(B-1)/2)^((B-1)/2) r_D^|d|
                         <=(1+r_D)/(1-r_D).            (BCS6.2)

Choose one fixed odd B satisfying the latter stronger bound. This
choice is independent of kappa and all time/mark-frequency data.
Plancherel and time-space measure identification, exactly as in
SSL5, prove BCS1.4 for the literal Euclidean position.

To prove the claimed UNIFORM frequency tails, first restrict the
lattice sum to |h|<=H. Its centers kappa0 h all belong to [-BH,BH],
so their finitely many stretched-exponential tails go to zero
uniformly for 1<=kappa0<B. The full integrals of all remaining
terms are bounded by the tail of the preceding summable weighted
series, uniformly in kappa0. Let H tend to infinity after this
split. This proves BCS1.5; a bound on total norms alone would not
have proved that compactness input.

## BCS7. What coarse copying and rescaling this includes

A fine carrier times an arbitrary convex coarse cosine mixture,

    epsilon cos(kappa B^j x+m_j v+theta_j)
          sum_i c_ji cos(kappa B^i x+u_ji v+phi_ji),
    sum_i |c_ji|<=1,

has Fourier variation at most epsilon and spatial word cost at
most D=2. The mixture can have arbitrarily many terms, depend on
the mark and time, and include transported coarse phases. Products
of at most D cosine factors, and convex mixtures of those products,
have the same properties with that D. These are common-state
coarse-copy coefficients, not latent-tag-dependent generators.

A fixed-degree polynomial gate is covered only after paying its
actual absolute Fourier coefficient sum. A bound on the gate's
pointwise absolute value does NOT imply BCS1.1. Unbounded degree
or unbounded Fourier variation are genuine exits from this theorem.

Translations and Galilean changes add unit phases and alter the
velocity frequencies. Kinetic scaling by r>0 sends the spatial
frequency factor to r^(1+sigma)kappa and rescales the mark argument,
while preserving Fourier variation, D and B. Thus this coefficient
class is closed under those changes, and BCS1.4--5 are uniform
on the fixed normalized time intervals after such changes.

The result allows arbitrary radial activity and is not obtained
by fitting the coefficient into a sparse radial-window class.
Its essential additional hypothesis is instead an absolute Fourier
budget with bounded spatial word cost. A uniform occupation overlap
or a classical Holder conclusion still requires its own original
source-family argument. The exact full-kernel target lacks this
Fourier structure and remains open.
