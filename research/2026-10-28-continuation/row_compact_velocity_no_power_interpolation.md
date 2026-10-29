# Compact velocity support does not supply the missing information power

Date: 2026-10-28. Author: `/root/audit_new`.
Status: complete analytic candidate; independent audit requested.
This strengthens NPI by giving a compactly supported phase prior. It is
still not a physical-time kinetic law and does not resolve the target.

## CNP1. Statement

Fix d=1, `0<sigma<2`, and any prescribed coefficient `c>0` in SE's
triangular smoother. There is one probability density of `(X,V,I)` with
binary `I` determined by X and compact support in both X and V such that,
for its exact triangular posterior `(p_h,b_h)`,

    integral_0^1 H(h) dh/h < infinity,
    integral_0^1 D(h) dh/h < infinity,                 (CNP1.1)
    integral_0^1 [J_A0(h)+J_(M_h-B_h)(h)] dh < infinity, (CNP1.2)
    integral_0^1 h^(-gamma) J_(M_h-B_h)(h) dh = infinity
                                      for every gamma>0. (CNP1.3)

H is binary conditional Shannon entropy, D binary posterior variance,
and J the ordinary, untilted Bernoulli KL energy as in BSD/NPI. Both
unweighted microscopic energy tails vanish. Every opposite-tag spatial
subcoupling has uniformly bounded logarithmic cost. All polynomial
moments of the prior are finite.

The proof uses amplitude averaging to obtain one fixed smoother/prior,
not a different prior for each h. A final dilation matches the prescribed
coefficient c exactly. The actual physical-time kinetic equation remains
an essential additional hypothesis absent from this construction.

## CNP2. A bounded compact velocity density with a finite source and sink

Let L be the symmetric unit sigma-stable velocity process with generator
A0, start it with a bounded probability density eta supported in
`(-1/4,1/4)`, and put

    tau=inf{t>=0: |L_t|>=1},
    m=E tau,
    rho(dv)=m^(-1) E integral_0^tau delta_(L_t)(dv) dt,
    kappa=Law(L_tau).

Then `0<m<infinity`: right continuity gives positive lifetime, and the
first jump of size greater than 2 forces exit and has a fixed positive
Poisson rate. Rho is a probability density supported in `[-1,1]`.
For short times the killed density is bounded by the full stable
convolution of eta and hence by `||eta||_infinity`. For `t>=1`, split
at t/2, use the stable density bound `C t^(-1/sigma)` for the remaining
increment and the exponential survival bound from jumps larger than 2.
This bounds the killed density by `C t^(-1/sigma) exp(-q t/2)`.
Integration proves `rho in L^infinity`.

Dynkin's formula gives, in distributions on R,

    A0 rho=(kappa-eta)/m.                              (CNP2.1)

The exit law has a finite logarithmic moment. Indeed, for every
`0<theta<min(1,sigma)`, the part of an exit jump with size greater than
3 has expected theta-power bounded by
`E tau integral_(|w|>3) C |w|^theta nu(dw)`, while all other exit
locations are bounded. This also proves a finite theta moment.

No regularity or strict positivity of rho beyond boundedness and its
unit integral is needed below. Translation continuity in L1 is enough.

## CNP3. Sparse spatial pairs and a Shannon Dini bound

Use NPI's spatial construction. Put `beta=1+1/sigma`,

    h_n=exp(-n^2), delta_n=h_n^beta, x_n=2^(-n),
    m_n=C_* n^(-6), sum_(n>=2) m_n=1/2.

Let beta_n be uniform on `[-delta_n/200,delta_n/200]`, and define

    mu_i^x(dx)=sum_(n>=2) m_n beta_n(x-x_n-i delta_n) dx,
    mu_i=mu_i^x tensor rho(v)dv, i=0,1.

The compact supporting intervals are disjoint. Every point of the nth
interval has distance at least `0.99 delta_n` from the entire opposite
support. Thus every opposite-tag subcoupling gamma obeys

    integral log_+(1/|x-y|) dgamma
      <=sum_n m_n log(100/(99 delta_n))<infinity.       (CNP3.1)

Temporarily allow an amplitude a in `[1,2]`: let `S_h^a` have exponent
`a Phi_h`, with Phi_h the prescribed SE exponent. Denote its binary
entropy by H(h,a). The spatial noise is one-dimensional symmetric
stable at scale `C a^(1/sigma) h^beta`.

Classify a noisy spatial observation by the tag of the nearest one of
the two compact spatial supports. From a point in the nth interval,
an error requires noise of magnitude at least `0.49 delta_n`. The
stable tail bound therefore gives an error probability

    e(h,a)<=C sum_n m_n min(1,(h^beta/delta_n)^sigma),

uniformly for `1<=a<=2`. For `L=log(1/h)` large, split at
`n=sqrt(L/2)`. The lower indices contribute at most
`C exp(-beta sigma L/2)` and the remaining masses at most `C L^(-5/2)`.
Consequently `e(h,a)<=C(1+L)^(-5/2)` for small h. Binary Fano's
elementary bound and the extra information in the velocity observation
give

    H(h,a)<=C (1+L)^(-5/2) log(2+L).                   (CNP3.2)

Hence `integral_0^1 H(h,a) dh/h` is finite uniformly in a. Variance is
bounded by a fixed multiple of entropy, proving the corresponding Dini
bound. This is a stronger, construction-specific input than LDB alone.

## CNP4. Compact support still permits finite full vertical information

Write `q_(i,h)^a=S_h^a mu_i`, `p=q_0+q_1`, and `b_i=q_i/p`.
All these smoothed densities are positive. Since A0 commutes with S,
CNP2.1 implies

    A0 q_i = m^(-1) S_h^a[mu_i^x tensor(kappa-eta)].   (CNP4.1)

The binary perspective identity in the vertical direction gives

    J_A0(p,b)=sum_i integral (-log b_i) A0 q_i.

It suffices to use this identity as an inequality after dropping the
negative source term in CNP4.1. A precise regularization is to pass
the two tag densities through a binary symmetric channel of error
epsilon. Its posterior stays in `[epsilon,1-epsilon]`, so the chain
rule follows from the L1 generator facts and a jump cutoff. Both its
tagged sources and sinks remain positive. Its receiving posterior is
at least `(1-epsilon)b_i` on the original i component; thus the same
logarithmic sink bound below applies to that component. The flipped
component has weight epsilon and posterior at least epsilon, so its
extra contribution is at most `epsilon log(1/epsilon)` per unit sink
mass. Thus an absolute constant pays the entire regularized sink.
Fatou on the nonnegative KL energies then gives the desired inequality
for the original posterior as epsilon decreases to zero.

BSD2's polynomial lower bound for g_h, its upper bound, the compact
support of the PRIOR mu_i, and its positive mass 1/2 yield

    -log b_i(o)<=C+C log(1/h)+C log(1+|o|),            (CNP4.2)

uniformly for `a in [1,2]`. Integrate this against the positive sink
`S_h^a(mu_i^x tensor kappa)`. The spatial centers are bounded, kappa
has a logarithmic moment, and the reference noise has uniformly finite
logarithmic moment for `h<=1,1<=a<=2`. Therefore

    J_A0(h,a)<=C(1+log(1/h)).                         (CNP4.3)

In particular its h integral is finite. This is full ordinary posterior
KL, not a quadratic energy. The compact velocity boundary is paid by
the actual finite source/sink identity of rho, not by a nonexistent
uniform translation-ratio estimate for a compactly supported density.

## CNP5. Amplitude averaging pays the oblique unweighted energy

Let G_h be the fixed symmetric generator with Fourier symbol `-Phi_h`.
For fixed h, `partial_a S_h^a=G_h S_h^a`. The same bounded convex
regularization as NPI7 gives the exact identity

    H(h,2)-H(h,1)=integral_1^2 J_Gh(p_h^a,b_h^a) da.  (CNP5.1)

No physical-time equation enters this identity. The derivative facts
needed for it hold on positive h and a intervals by SE's kernel proof.
The generator with symbol `-a Phi_h/h` is exactly
`M_h^a-B_h^a`. Hence its information energy is

    J_(M^a-B^a)(h,a)=(a/h) J_Gh(p_h^a,b_h^a).        (CNP5.2)

Multiply CNP5.1 by 1/h and integrate. CNP3.2 and Tonelli imply

    integral_1^2 integral_0^1
        J_(M^a-B^a)(h,a) dh da < infinity.            (CNP5.3)

Thus for almost every ONE fixed amplitude `a in [1,2]`, the entire
unweighted oblique energy is finite. Fix any such a henceforth.
There is no scale-dependent selection of amplitudes or priors.

## CNP6. A positive KL contribution on every sparse scale band

This step holds for EVERY fixed positive amplitude a, including the
one selected above. Put `epsilon_n=h_n^(1/sigma)` and write
`h=h_n t`, `1<=t<=2`. Let beta_0 be uniform on `[-1/200,1/200]`.
For the nth component alone, exact kinetic scaling gives

    (delta_n/m_n) q_(i,h,n)(x_n+delta_n y,v)
      = integral beta_0(z) g_t^a(y-i-z,u)
                                rho(v-epsilon_n u) dz du.

Translation continuity of rho in L1 and dominated convergence show
that, locally in `(t,y)` and in L1 in v, this tends to

    rho(v) f_(i,t)^a(y),
    f_(i,t)^a = beta_0 * (spatial marginal of g_t^a)(.-i).  (CNP6.1)

The same convergence holds jointly integrated over `1<=t<=2`.
Every f_i is strictly positive, smooth, and has integral one.

The other spatial components vanish after this rescaling. On any fixed
bounded y interval their centers are separated from x_n by at least
`c 2^(-n)` for large n. Integrating in v and using the one-dimensional
stable spatial-density upper bound gives an upper bound

    C (delta_n^(1+sigma)/m_n) 2^(n(1+sigma)) ->0       (CNP6.2)

for their rescaled L1 mass, uniformly on the t interval. Thus (CNP6.1)
also holds for the complete tagged densities.

Restrict the oblique energy to shears `r=h u`, `1/4<=u<=1/2`, marks
`w=epsilon_n W`, `1<=W<=2`, and a bounded rescaled base interval in y.
The receiving coordinates become

    (y,v) -> (y-tuW, v+epsilon_n W).

The preceding L1 convergence persists jointly under these translations:
the shifts in y are bounded and the velocity shifts tend uniformly to
zero. Along a subsequence there is almost-everywhere convergence of
both departure and receiving densities; Fatou for the nonnegative KL
integrand therefore gives

    liminf_(n->infinity) (1/m_n)
       integral_(h_n)^(2h_n) J_(M^a-B^a)(h,a) dh
      >= C_a integral_1^2 integral_(1/4)^(1/2) integral_1^2
          integral rho(v) [f_0(t,y)+f_1(t,y)]
            KL(B_t(y)||B_t(y-tuW)) dy dv
                         (1-u)|W|^(-1-sigma) dW du dt,  (CNP6.3)

where `B_t=f_1/(f_0+f_1)` and y may be restricted to a sufficiently
large fixed bounded interval. The coefficient `C_a=ac>0` includes the
chosen normalization of the stable measure. In deriving this formula,
`nu(d(epsilon_n W))=h_n^(-1)nu(dW)` cancels `dh=h_n dt`;
the base spatial Jacobian cancels the factor `1/delta_n` in q.

The right side is strictly positive for a suitable bounded y interval.
Indeed B_t is continuous and nonconstant: if it were constant, the
two unit-mass densities f_0 and its unit translate f_1 would coincide,
which is impossible for an integrable positive function. If the KL
integral were zero on every bounded y interval, B_t would be invariant
under all translations in an open interval of values `tuW`, forcing it
to be constant. Hence one sufficiently large bounded interval has a
positive integral. Positivity
at one point then persists on a positive-measure neighborhood in
`(t,u,W,y)`. Integrating rho contributes its positive unit mass.

The argument applies to every subsequence, since the relevant strong
L1 convergence is for the full sequence and every subsequence has an
almost-everywhere convergent refinement. Consequently, for all large n,

    integral_(h_n)^(2h_n) J_(M^a-B^a)(h,a) dh >= c_a m_n. (CNP6.4)

The bands are disjoint. For each gamma>0 their h^(-gamma)-weighted
contributions are at least `c_a (2h_n)^(-gamma) m_n`, which tend to
infinity. This proves failure of EVERY positive power gain.

## CNP7. Matching any prescribed smoother coefficient

Amplitude a was selected once in CNP5. Apply the common phase dilation
`(X,V)->ell(X,V)`, where `ell=a^(-1/sigma)`, to the fixed prior.
Stable homogeneity gives

    dilation_ell (S_h^a mu) = S_h^1 (dilation_ell mu).

Thus the resulting posterior is exactly that for the originally
prescribed coefficient c. Entropy and variance are unchanged. A stable
jump energy with the original coefficient acquires the factor
`ell^(-sigma)=a`, exactly compensating the amplitude in CNP5.2; the
vertical energy is changed only by this finite constant. Compact
supports, all moments, the spatial tag, and the logarithmic subcoupling
bound are preserved. CNP1 follows for the prescribed smoother.

## CNP8. Scope

Unlike the Cauchy-based NPI example, this construction has a compact
phase prior and even a Shannon Dini budget. It still simultaneously has
finite full vertical and oblique information integrals and no additional
negative power of scale. Therefore compact alive support, viewed only
as a property of the prior, cannot supply the missing interpolation.

The velocity density is an occupation measure of a killed stable process,
but the PAIR `(X,V)` used here is a static product prior. It is not being
asserted to solve the kinetic transport equation in physical time, to
retain its spatial tag along actual trajectories, to have tagged full
support, or to carry the sharp-failure live supermartingale. Those
dynamical requirements remain genuine possible sources of additional
information and are not counterexampled by this note.

Dependencies: SE4--SE7 and positive-scale L1 generator facts; BSD2's
polynomial reference-kernel lower bound; NPI7's exact auxiliary binary
entropy identity. The new ingredients are the killed-velocity source/sink
prior, the Shannon Dini estimate, amplitude averaging, and the rescaled
positive-information lower bound on sparse bands.
