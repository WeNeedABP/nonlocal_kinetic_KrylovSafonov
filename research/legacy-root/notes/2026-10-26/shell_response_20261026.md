# Spatial shell response and actual-law Fourier decay from velocity pair energy

Date: 2026-10-26. Author: `/root/fresh_target_attack/crossing_cycle`.
The integrated-time and all-shell sharpening was proposed by
`/root/fresh_target_attack`; the fixed-phase calculation was independently
reconstructed by `/root/fresh_target_attack/crossing_cycle/pair_entropy_check`
in `shell_response_independent_check_20261026.md`.

Status: author-checked auxiliary theorems; separate complete review pending.
SR8 gives a full-class all-dimensional actual stopped-law Fourier estimate. It does
not give spatial uniform integrability or solve the Holder target.

Targeted earlier sources: SUMMARY's DO1, ARI, and GSF entries; complete
locally available `geometric_shell_focus_integrability_20261025c.md`.
The older DO1 and ARI source files were not locally materialized and are
not imported as proof inputs. All formulas below are proved directly.
For SR8, the subsequently materialized complete `velocity_slab.md`, frozen
`3f65b913c359299715b94c7002dc9d2f8d9a5619`, and complete
`fractional_dispersion_core_transfer_20261025.md`, frozen
`4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de`, were read. Only VS1--3 and
FDC1 are imported. The all-sigma scope of FDC1 is separate from the
additional restrictions on FDC2 and later sections.

Sections SR1--7 work in d=1, with 0<sigma<2, on a spatial circle or on the real line.
The strongest theorem SR0 and its proof SR8 hold in every d>=1.
The Fourier convention in velocity is

    p_hat(eta)=integral_R exp(-i eta v)p(v)dv.

The additive stable generator has multiplier -kappa|eta|^sigma, kappa>0.
Constants may depend on sigma,kappa and a stated uniform coefficient
bound. The spatial frequency k is nonzero; on the circle take k integer.

## SR0. Strongest conclusion: actual stopped spatial marginals

Let (X,V) be an existing actual d-dimensional kinetic process with X'=V and an
increment-even predictable velocity jump kernel between lambda and
Lambda times |w|^(-d-sigma), up to a stopping time zeta<=T. Assume
that V is a pure-jump semimartingale, has no continuous martingale part,
and has zero velocity drift under symmetric truncation, exactly as in
VS3 and SCI. Assume |V_0|<=R0. The actual full-stable SCI approximants are admitted examples;
no raw measurable martingale-problem existence assertion is made.
Retain the triggering exit state in stopped identities, and let

    mu_t(A)=P(t<zeta,(X_t,V_t) in A)

be the surviving subprobability law. There are structural beta>0 and C
such that beta<min(1,sigma) and, for every spatial frequency |xi|>=1,

    integral_0^T |integral exp(-i xi dot x)mu_t(dx,dv)|dt
       <=C |xi|^(-beta/[2(1+sigma)]).                       (SR0.1)

C also depends on T and R0. The proof in SR8 applies to unrestricted
laws by taking the stop only at T, and to arbitrary original stopping
rules. It requires no density of mu_t and no conditional velocity L2
bound. It is uniform in the actual microscopic approximation cutoff.

This strengthens a fixed-clock Fourier estimate to an integral of the
absolute value of the instantaneous spatial Fourier coefficient. It
does not imply spatial absolute continuity or uniform integrability.
In particular it cannot by itself upper-bound OCS's posterior smoothing
loss. SR1--7 provide the elementary response formulas and clarify which
stronger prior assumptions are unnecessary after SR8's energy argument.

## SR1. Exact additive kinetic Duhamel trace

Consider zero initial data and

    partial_t q+v partial_x q=-kappa |D_v|^sigma q+S.

For its k-th spatial Fourier mode, Fourier transformation in v gives

    partial_t q_hat_k-k partial_eta q_hat_k
        =-kappa|eta|^sigma q_hat_k+S_hat_k.

Consequently its spatial marginal coefficient m_k(t)=q_hat_k(t,0) is

    m_k(t)=integral_0^t D_k(t-s) S_hat_k(s,k(t-s))ds,
    D_k(tau)=exp[-kappa |k|^sigma tau^(1+sigma)/(1+sigma)].     (SR1.1)

The sign of the velocity characteristic is positive when followed from
the final eta=0 back to source time s. Reversing kinetic transport only
reverses the argument k(t-s), without changing the estimates below.

For smooth rapidly decreasing data the formula is ordinary Fourier
calculus. The estimates below extend the marginal trace to the stated
L1-in-time/L2-in-velocity source spaces. No pointwise trace of a general
L2 Fourier transform is assumed: after setting tau=t-s, the map
(s,tau) -> (s,k tau) is nonsingular, so representatives agree for almost
every source-time/age pair. The resulting output is defined for almost
every t and belongs to L1(0,T).

## SR2. An integrated-time bound allowing arbitrary temporal phases

Tonelli followed by eta=|k|tau and Cauchy--Schwarz gives

    ||m_k||_L1(0,T)
      <= |k|^(-1) integral_0^T integral_0^infinity
          exp[-kappa eta^(1+sigma)/((1+sigma)|k|)]
          |S_hat_k(s,sign(k)eta)| d eta ds
      <= C |k|^(-1+1/[2(1+sigma)]) ||S_k||_L1_t L2_v.       (SR2.1)

Plancherel constants are included in C. If S_k=partial_vv R_k in
distributions, the same calculation with the factor eta^2 yields

    ||m_k||_L1(0,T)
      <= C |k|^(-1+5/[2(1+sigma)]) ||R_k||_L1_t L2_v.       (SR2.2)

Indeed the squared weights integrate respectively like
|k|^(1/(1+sigma)) and |k|^(5/(1+sigma)). These are integrated-time
statements. The source may choose an arbitrary measurable velocity
phase at each source time; no fixed-prior or fixed-phase assumption is
used in SR2.1--2.

The same bounds hold for finite clock measures with L2-valued source
density, replacing the time integral of the L2 norm by its total
variation. This follows from the identical Tonelli argument, first for
simple time atoms and then by Bochner integration.

## SR3. Bounded even shell coefficients and a mixed prior norm

Let a finite nonnegative prior on (x,v) have a disintegration

    p_s(dx,dv)=mu_s(dx) p_s(x,v)dv,
    N_s=integral ||p_s(x,.)||_L2_v mu_s(dx)<infinity.          (SR3.1)

This is a measure-in-x, L2-in-v norm. It permits singular spatial
marginals. A change of dominating spatial measure does not change N_s.
For a probability law one may take mu_s to be its spatial marginal and
p_s(x,.) to be its conditional velocity density.

On the shell r<=|w|<2r let b_s(x,v,w)=b_s(x,v,-w) be measurable with
|b_s|<=B. It need not be smooth in v, x, time, or w. Let J_r be the
backward velocity operator

    J_r phi(x,v)=integral_shell [phi(x,v+w)-phi(x,v)]
                         b_s(x,v,w)|w|^(-1-sigma)dw.

The k-mode of S_r=J_r^*p has the exact form

    S_(r,k)(v)=integral_shell [a_(s,w,k)(v-w)-a_(s,w,k)(v)]
                                           |w|^(-1-sigma)dw,
    a_(s,w,k)(v)=integral exp(-ikx)b_s(x,v,w)p_s(x,v)mu_s(dx).

Minkowski gives ||a_(s,w,k)||2<=B N_s. Thus

    ||S_(r,k)||2<=C B r^(-sigma) N_s.                         (SR3.2)

Evenness gives a_(s,w,k)=a_(s,-w,k) and hence

    S_hat_(r,k)(eta)
      =integral_shell [cos(eta w)-1] a_hat_(s,w,k)(eta)
                                           |w|^(-1-sigma)dw.

More strongly S_(r,k)=partial_vv R_(r,k), where

    R_(r,k)(v)=1/2 integral_shell |w|^(-1-sigma)
        integral_(-|w|)^(|w|) (|w|-|z|)a_(s,w,k)(v+z)dz dw.

The triangle kernel has L1 norm w^2. Therefore

    ||R_(r,k)||2<=C B r^(2-sigma) N_s.                       (SR3.3)

These are adjoint identities. In particular the shell acts on the
PRODUCT b p before the translation; it is not permissible to replace
J_r^*p by b J_r p for a source-dependent coefficient.

## SR4. Each mismatched shell decays; all dyadic shells are summable

Put r0=|k|^(-1/(1+sigma)). Combining SR2 with SR3 gives

    ||m_(r,k)||_L1(0,T)
      <=C B sqrt(r0)
          min{(r/r0)^(2-sigma),(r/r0)^(-sigma)}
          integral_0^T N_s ds.                              (SR4.1)

For small shells use the second-derivative primitive; for large shells
use the direct adjoint norm. Since both sigma and 2-sigma are positive,
summing over any disjoint dyadic shell decomposition yields

    ||sum_j m_(r_j,k)||_L1(0,T)
       <=C_(sigma,kappa) B |k|^(-1/[2(1+sigma)])
                                      integral_0^T N_s ds.   (SR4.2)

The constant is independent of shell count and microscopic cutoff.
One first proves the statement for finitely many shells. The absolute
sum of their output L1 norms then defines the infinite-shell marginal
response. No radial-label regularity or independence among shells is
used. This gives an exact obstruction to obtaining an order-one
integrated spatial response independently from every finer shell while
the mixed prior budget stays uniformly bounded.

If an ACTUAL finite-cutoff forward law satisfies its original equation
with an additive stable floor and the remaining shell coefficients,
then Duhamel and SR4 apply with that actual law in N_s. The conclusion
is conditional on integral N_s: it is not a bound for that norm.
No cutoff-uniform conditional velocity L2 estimate is asserted here.
For the homogeneous additive contribution, arbitrary finite initial
mass M gives the separate bound C M |k|^(-sigma/(1+sigma)), by integrating
D_k(t) and using the elementary Fourier bound by total mass.

## SR5. Fixed velocity phases: the sharper r gain and sharpness

For comparison take a fixed p and the explicit linear forcing

    S(t,x,v)=epsilon r^(-sigma) a(t) exp(ikx+i eta0 v)p(v).

With k=K r^(-1-sigma), eta0=E/r, the exact formula is

    m_k(t)=epsilon integral_0^(t/r^sigma)
       a(t-r^sigma z) D_K(z) p_hat((Kz-E)/r)dz,
    D_K(z)=exp[-kappa |K|^sigma z^(1+sigma)/(1+sigma)].       (SR5.1)

Thus for 1<=q<=infinity, by Holder and a change of variable,

    |m_k(t)|<=C_(K,q) epsilon ||a||infinity
                                  r^(1/q)||p_hat||_Lq.     (SR5.2)

The q=1 case is O(r); q=2 is O(sqrt(r)); q=infinity gives only O(1).
For the exact additive-shell forcing

    S=epsilon a(t) exp(ikx) J_r[exp(i eta0 v)p(v)],
    J_r phi=integral_(r<=|w|<2r) [phi(v+w)-phi(v)]
                                       |w|^(-1-sigma)dw,

insert the bounded factor -psi(Kz) in SR5.1, where

    psi(theta)=integral_(1<=|y|<2)(1-cos(theta y))|y|^(-1-sigma)dy.

The same bounds hold. In contrast, exp(i eta0 v)J_r p inserts
-psi(Kz-E); this different operator ordering has extra suppression at
resonance and is not the adjoint of a coefficient-modulated shell.

When K,E>0, a=1, and the observation age exceeds (E/K)r^sigma by a
fixed positive multiple of r^sigma, dominated convergence for a
Schwartz p gives

    m_k(t)/(epsilon r)
       -> [2pi p(0)/K] D_K(E/K),

with the additional factor -psi(E) for the exact shell. Thus the smooth
fixed-prior r gain is attained. A concentrated prior
p_r(v)=r^(-1)P(v/r), with a Gaussian P, instead has an order-one limit.
The mixture (1-sqrt(r))p0+sqrt(r)p_r has uniformly bounded L2 norm and
attains the sqrt(r) scale in the uniform L2 class. These are statements
about the displayed linear input-output problem.

Arbitrary temporal phases can focus at ONE chosen terminal time. For
example eta0(s)=k(T-s) makes p_hat(k(T-s)-eta0(s))=p_hat(0)=1 for every
source time when p is a probability density. The exact-shell response
at T tends to a nonzero constant as r decreases. This does not contradict
SR2 or SR4: the integrated-time response is still small. A pointwise-in-
time r gain must not be asserted under arbitrary moving phases.

There is nevertheless a sharper integrated version for a modulation of
a possibly time-dependent smooth prior. At each fixed s, translation
of p_hat_s by eta0(s) does not change its L1 norm. Applying Tonelli to
SR1 and using the bounded shell symbol therefore gives

    ||m_k||_L1(0,T)<=C epsilon r integral_0^T ||p_hat_s||1 ds  (SR5.3)

at the matched k. This permits arbitrary eta0(s). It requires the
displayed Fourier-L1 prior budget; arbitrary bounded v-dependent shell
coefficients only have the L2 estimate SR4 without further information.

## SR6. Actual additive priors and actual receiving-record inputs

One genuine actual-prior application is spatially homogeneous additive
evolution p_s=P_s H, where H is a probability density in L2. Plancherel
and the stable multiplier give ||p_s||2<=||H||2. The first linear response
to ANY finite collection of bounded even shell perturbations then obeys
SR4 with integral N_s<=T||H||2, uniformly in the collection. This is a
linear response around an actual additive law, not a nonlinear estimate
for the perturbed law. For any initial probability measure and s>=g>0,
the same additive smoothing gives ||p_s||2<=C g^(-1/(2sigma)); its Fourier
L1 norm is at most C g^(-1/sigma), so SR5.3 also applies to modulations.

A distinct useful input comes from LCO/LFD. An actual common receiving
record has the form

    nu(ds,dx,dv)=mu(ds,dx) H(v)dv,

with a fixed receiving density H in L2 and an arbitrary finite original
clock-position measure mu. Its mixed norm integrated in clock is exactly
mu(1)||H||2. It may be used as an input to SR3--4 without any density in
x and without regularity of the pre-reset conditional velocity law.
Consequently the ADDITIVE response to shell operators applied to this
actual receiving measure has the bound

    ||m_k||_L1_t<=C B |k|^(-1/[2(1+sigma)]) mu(1)||H||2.    (SR6.1)

The original uniform receiving density belongs to L2; a smooth receiving
weight supported inside its ball also belongs to L2 and is dominated by
a fixed multiple of it. A smooth H is available when Fourier-L1 estimates
are additionally needed.

SR6.1 is an exact operator estimate for an actual record used as INPUT.
It does not identify the natural original forward source K^*p with a
shell operator applied to that receiving record. After a reset, transport
and further original collisions change the conditional velocity prior.
Its mixed norm over a subsequent interval is a separate obligation.
Even free transport of delta_(x=0) times H(v)dv has conditional velocity
delta_(v=x/t) at each t>0, showing why a product receiving law is not
preserved merely by transport. This last diagnostic deletes collisions
and is not a full-kernel counterexample.

## SR7. A smooth receiving TEST does not repair an arbitrary singular prior

This final calculation distinguishes a smooth receiving input from a
smooth terminal test. Take the linear source, maintained for 0<s<T,

    S_r(s,x,v)=exp(ikx) J_r delta_0(v),
    k=K r^(-1-sigma), K>0.

The prior delta_0 is deliberately arbitrary; it is not asserted to be
an actual positive-age original velocity law. For full marginal testing,
SR1 gives exactly

    m_k(t)=-integral_0^(t/r^sigma) psi(Kz)D_K(z)dz.

For every fixed t>0 this tends to the strictly negative constant
-integral_0^infinity psi(Kz)D_K(z)dz. The response therefore has no
vanishing L1-in-time bound on a fixed positive observation interval.

The same conclusion survives a smooth compact receiving TEST H with
H(0)>0. The additive dual velocity semigroup is

    P_tau^k H(v)=(1/(2pi)) integral H_hat(eta)
       exp[i(eta-k tau)v]
       exp[-kappa integral_0^tau |eta-k s|^sigma ds]d eta.

The tested response is integral_0^t J_r P_tau^k H(0)d tau.
Set tau=r^sigma z and w=r y. For each fixed z,y, dominated convergence
in eta gives

    P_(r^sigma z)^k H(r y)
       -> H(0) exp(-iKzy)D_K(z).

Also, uniformly in eta,

    integral_0^tau |eta-k s|^sigma ds
       >=c_sigma |k|^sigma tau^(1+sigma).

Since H_hat is integrable, the shell difference after rescaling is
dominated by C||H_hat||1 exp[-c z^(1+sigma)]. A second dominated
convergence argument therefore gives, for each fixed t>0,

    integral H(v)q_k(t,v)dv
       -> -H(0) integral_0^infinity psi(Kz)D_K(z)dz !=0.     (SR7.1)

The same domination gives convergence in L1 on any fixed interval
[g,T], g>0. Thus smooth terminal receiving averaging alone does not
supply the missing prior Fourier/L2 budget. This is an exact linear
arbitrary-prior obstruction, not an admissible target counterexample.

## SR8. Actual velocity pair energy replaces the mixed-L2 hypothesis

### SR8a. The imported actual energy is valid for every sigma and direction

Fix a unit vector e and take an independent copy of the entire stopped
construction. The scalar difference A=e dot (V-V') has increment-even
predictable kernel between 2c_(d,sigma)lambda and
2c_(d,sigma)Lambda times |u|^(-1-sigma), before min(zeta,zeta',T).
It also has zero symmetric-truncation drift and no continuous martingale
part, by the explicit SR0 hypotheses.
This is exactly the projected-kernel computation in VS2, applied to
both copies. Its constants do not depend on e. Independence eliminates
simultaneous jumps; dependence of either coefficient on its own full
history is allowed. FDC1's VS1--3 argument therefore supplies kappa0>0
uniformly in e. Choose for example

    0<beta<=min(kappa0/2,1/2),    beta<sigma.

The FDC1 bound followed by monotone convergence gives

    integral_0^T I_beta(mu_t^e)dt<=C(1+T),
    I_beta(mu_t^e)=double_integral |u-u'|^(-beta)
                                      mu_t^e(du)mu_t^e(du').           (SR8.1)

Here mu_t^e is the e-projected velocity marginal of the SURVIVING law. Both survival
indicators are exactly the common independent-copy stop. This statement
holds for all 0<sigma<2; no FDC2 restriction is used. It is valid for each
actual SCI full-stable approximant, uniformly in its cutoff. At times
where the energy is infinite the estimates below have infinite right
side; SR8.1 makes that set negligible.

### SR8b. Complex measures dominated by the actual velocity marginal

If nu is any complex finite measure with |nu|<=B mu, where mu is a finite
nonnegative measure, then for every R>0

    integral_(|eta|<=R) |nu_hat(eta)|^2 d eta
        <=C B^2 R^(1-beta) I_beta(mu).                        (SR8.2)

Proof: the triangular Fourier weight (1-|eta|/(2R))_+ is at least 1/2
on [-R,R]. Its inverse Fourier kernel is a nonnegative constant multiple
of R sinc^2(R(v-v')). Express its quadratic form against nu and conjugate
nu, take the absolute value of the complex measure, and use

    sinc^2(Rz)<=C min(1,|Rz|^(-2))<=C |Rz|^(-beta).

The condition 0<beta<1 is more than enough. The diagonal is harmless
when the right side is finite; otherwise the inequality is automatic.
This argument uses positivity of the Fejer kernel, not an unjustified
pointwise comparison of Fourier transforms of dominated measures.

Let W_R(eta)=exp[-c(|eta|/R)^(1+sigma)]. Decomposing eta into dyadic
bands in SR8.2 and using exponential decay gives

    integral W_R |nu_hat|^2<=C B^2 R^(1-beta)I_beta(mu).

Cauchy--Schwarz with the same weight therefore yields, for j=0 and j=2,

    integral W_R(eta)|eta|^j |nu_hat(eta)|d eta
       <=C B R^(j+1-beta/2) I_beta(mu)^(1/2).                (SR8.3)

All of these estimates are uniform in the measurable complex multiplier
that produced nu. In particular no conditional velocity density is used.

### SR8c. Exact original-law Duhamel formula, including killing

Fix xi!=0, put k=|xi| and e=xi/k, and split the actual predictable coefficient as

    K_s(w)=[lambda+b_s(w)]|w|^(-d-sigma),
    0<=b_s(w)<=Lambda-lambda, b_s(w)=b_s(-w).

The coefficient may depend on the full alive state and its history.
Let kappa be the d-dimensional Fourier constant of the lambda-stable
floor and use D_k from SR1. For each s,w define a complex measure on
the scalar projected velocity u=e dot v by

    nu_(s,xi,w)(A)
      =E[1_{s<zeta} exp(-i xi dot X_s)b_s(w)1_{e dot V_s in A}].

Predictable left limits can be used throughout; deterministic-time
versions agree almost everywhere in s. Its total variation obeys

    |nu_(s,xi,w)|<=(Lambda-lambda) mu_s^e.                   (SR8.4)

For a fixed terminal time t, use the bounded additive backward test

    Phi_s^t(x,v)=D_k(t-s) exp[-i xi dot (x+(t-s)v)].

Its physical transport and stable-floor generator cancel exactly.
There is no additional velocity drift or continuous covariance term,
by SR0's semimartingale assumptions.
The stopped original formula at t wedge zeta gives

    m_xi(t)=D_k(t) E exp[-i xi dot (X_0+tV_0)] - E_xi(t)+F_xi(t),
    E_xi(t)=E[1_{zeta<=t}D_k(t-zeta)
                         exp[-i xi dot (X_zeta+(t-zeta)V_zeta)]],
    F_xi(t)=integral_0^t D_k(t-s) integral_(R^d)
          [cos(k(t-s)e dot w)-1] nu_hat_(s,xi,w)(k(t-s))
                                    |w|^(-d-sigma)dw ds.     (SR8.5)

The hat on nu in this formula is its one-dimensional u transform.
Here m_xi(t)=E[1_{t<zeta}exp(-i xi dot X_t)]. The retained exit term is essential:
its velocity may overshoot, but its exponential has modulus one.

For the actual interlacing approximants this is the ordinary stopped
semimartingale formula. For an already existing process with the stated
compensator, localize velocities and pass to the limit. The transport
terms cancel before taking expectations, so no first velocity moment
is needed when sigma<=1. The collision integrand is bounded by a
structural multiple of |k(t-s)|^sigma using evenness, and all test and
terminal values are bounded. These give the required dominated limits.
No construction or uniqueness of a raw rough process is asserted.

Both the initial and retained exit contributions satisfy

    ||initial||_L1(0,T)+||E_xi||_L1(0,T)
        <=C k^(-sigma/(1+sigma))=C r0^sigma.                 (SR8.6)

For the exit contribution, Tonelli against its positive exit-time law
of total mass at most one gives the same integral of D_k as the initial
term. It is not necessary to smooth or differentiate that exit law.

### SR8d. Actual shell response and summation

Apply Tonelli to the absolute value of F_xi, set eta=k(t-s), and put
R=k^(1/(1+sigma))=1/r0. For one d-dimensional shell r<=|w|<2r,
(SR8.3--4) and |1-cos(eta e dot w)|<=min(2,eta^2|w|^2/2) give

    ||F_(r,xi)||_L1(0,T)
      <=C r0^(beta/2)
        min{(r/r0)^(2-sigma),(r/r0)^(-sigma)}
                integral_0^T I_beta(mu_s^e)^(1/2)ds.         (SR8.7)

This is the actual-prior counterpart of SR4.1. The frequency measures
nu_(s,xi,w) are allowed to change arbitrarily with time and shell, so no
independent-phase or fixed-prior assumption is hidden in the bound.

Sum the two geometric tails, or directly integrate
min(1,R^2|w|^2)|w|^(-d-sigma)dw=C_(d,sigma) R^sigma. Then SR8.1 and
Cauchy--Schwarz in s yield

    ||F_xi||_L1(0,T)
       <=C r0^(beta/2) sqrt(T integral_0^T I_beta(mu_s^e)ds)
       <=C r0^(beta/2).                                    (SR8.8)

Together with SR8.6 and beta<sigma, this proves SR0.1. In particular
arbitrarily many fine radial shells cannot each generate a persistent
order-one spatial Fourier bias in the integrated occupation of these
actual laws. A narrow terminal focusing window remains compatible with
the result, as does singular projected spatial occupation.

## Exact remaining interface

SR8 replaces the earlier mixed-L2 premise by an actual full-class
velocity-pair energy budget for this Fourier response question. Its
output is a small positive Fourier-decay power, uniform over the stated
actual stopped laws. It does not establish absolute continuity or
uniform integrability of projected spatial occupations, nor a signed
comparison on LCO's path-dependent near-meeting subrecord. A later
argument would have to retain substantially more than separate Fourier
modes to obtain OCS's required upper bound on posterior color loss.

SR6.1 remains a separate operator estimate for a smooth actual receiving
record used as an additive forcing input. The full Holder target and
the original signed spatial upper comparison remain unresolved.
