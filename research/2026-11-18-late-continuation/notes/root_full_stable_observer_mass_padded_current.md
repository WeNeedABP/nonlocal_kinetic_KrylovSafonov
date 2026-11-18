# The mass-padded current admits the genuine full stable kinetic observer

Date: 18 November 2026 UTC. Author: `/root`.
Identifier: **FSO31**, version 3.
Status: proposed complete observer extension of EMB31;
independent audit requested. The actual signed covariance remains open.

EMB31's positive mass term removes its source/output endpoint-ratio
loss. A genuine full stable observer can therefore replace the
tempered observer. The missing technical points are finite physical
currents and the true stable fine tails. They are verified below
without asserting a density for the rough physical law.

## 1. The observer is an independent additive law

Fix `0<sigma<2`, `a>0`, and `nu(dw)=|w|^(-d-sigma)dw`.
Let L be the isotropic Levy process of intensity `a nu`, independent
of every actual physical law. Put

    Y_r=(integral_0^r s dL_s, L_r),
    D_s w=(sw,w),
    K_r=law-density(Y_r).                                (FSO1)

The normalization constant c_(d,sigma)>0 in its characteristic
function is retained:

    K_r_hat(xi,eta)
      =exp[-a c_(d,sigma) integral_0^r |s xi+eta|^sigma ds].
                                                               (FSO2)

Thus, distributionally and later classically in L1 at positive r,

    partial_r K_r=L_(a,D_r)K_r.                          (FSO3)

No actual state-dependent coefficient is being frozen or replaced.
This is only the observation noise used in the conditional risk.
Its exact scaling is

    K_r(y)=r^(-Q) K_1(S_r^(-1)y),
    S_r=diag(r^(1+1/sigma)Id,r^(1/sigma)Id),
    Q=d(1+2/sigma).                                      (FSO4)

## 2. Positive density, L1 derivatives, and finite Fisher information

Write `b=sigma/2 in (0,1)`. The usual subordination identity here is
immediate from characteristic functions: take a positive stable
subordinator S with

    E exp(-z S_t)=exp[-a c_(d,sigma) t z^b]

and an independent Brownian motion with covariance `2t Id`.
Conditional on S, the vector Y_1 in FSO1 is centered Gaussian with
covariance `2 C_S tensor Id`, where

    C_S=integral_0^1 (s,1)^T(s,1) dS_s.                (FSO5)

The characteristic function of this Gaussian mixture is exactly
FSO2. This supplies the identity also for the stochastic integral
without needing a pathwise differentiable time change.

Let `J_0=[0,1/4]`, `J_1=[3/4,1]`, and write `S(J)` for their
subordinator masses. There is an absolute c>0 such that

    C_S tensor Id >= c min(S(J_0),S(J_1)) Id.           (FSO6)

Indeed, for any vector pair `(xi,eta)`, at least one of the two
intervals has `|s xi+eta|>=c_0 sqrt(|xi|^2+|eta|^2)` throughout.
Otherwise choose a point of small norm in each interval. Their
distance is at least one half, which first bounds |xi| and then
|eta| by an arbitrarily small multiple of the original norm, a
contradiction. Integrating on that interval proves FSO6. The
possibly different interval for different test vectors is harmless
because the lower bound uses the minimum of both masses.

Every negative moment of each positive S(J) is finite. For p>0,
Tonelli and the Gamma integral give exactly

    E S(J)^(-p)
      =Gamma(p/b)/[b Gamma(p)]
                          [a c_(d,sigma)|J|]^(-p/b).   (FSO7)

The inverse minimum is bounded by the sum of the two inverse powers.
Consequently the Gaussian mixture has bounded derivatives of every
order and belongs to `W^(m,1)` for every finite integer m: the L1
norm of a Gaussian derivative of order m is bounded by
`C_m ||C_S^(-1)||^(m/2)`. Differentiation and mixture are justified
by FSO7. The analogous Gaussian supremum bound uses additionally
`det(C_S)^(-d/2)` and is still integrable. Every Gaussian in the
mixture is positive; hence K_1 is smooth and strictly positive,
with a positive minimum on every compact set.

Mixture convexity of Fisher information follows directly from
pointwise Cauchy--Schwarz on the Gaussian scores. It yields

    integral |grad K_1|^2/K_1
      <=E integral |grad G_(C_S)|^2/G_(C_S)
      <=C_d E tr(C_S^(-1))<infinity.                   (FSO8)

Only this integrated bound is used. No uniform pointwise logarithmic
derivative of K_1 is claimed.

In particular, with `eta_w=|w|r^(-1/sigma)`, scaling and translation
in `W^(2,1)` give

    ||delta_(D_r w)^2 K_r||_1<=C min(eta_w^2,1),
    ||sqrt(K_r(.+D_r w))-sqrt(K_r)||_2^2
                                     <=C min(eta_w^2,1).       (FSO9)

The second inequality follows by integrating the first derivative
of sqrt(K_r) along a translation segment, and the large-translation
bound follows from its L2 norm. These estimates also show that the
generator in FSO3 belongs to L1, with norm at most C/r, and justify
the L1 form of the shape identity on every positive age interval.

## 3. Finite Brier and covariance currents for arbitrary actual priors

At a fixed physical time let `rho_i=h mu_i` be any finite positive
actual tagged priors of total mass at most m_*. Put

    P_i=K_r*rho_i in the free chart,  P=P_0+P_1,  u=P_1/P.

Zero tag populations may be omitted. Positive ones yield positive
P_i at every output. For every translation d and two pairs of
nonnegative numbers with totals P,P', normalization of their square
root vectors gives the elementary bound

    P |u-u'|^2
       <=16 sum_i (sqrt(P_i)-sqrt(P_i'))^2.             (FSO10)

For completeness, the posterior is the square of the second
coordinate of the normalized square-root vector. Squaring is
2-Lipschitz on `[0,1]`, and normalizing a nonzero vector costs at
most twice its relative difference. This proves the constant 16.
The same estimate holds with P and P' interchanged.

Hellinger distance contracts under convolution with the same finite
prior. Pointwise Cauchy--Schwarz shows

    integral (sqrt(P_i')-sqrt(P_i))^2
       <=rho_i(total) integral (sqrt(K_r')-sqrt(K_r))^2.

Combining with FSO9 gives

    integral (P+P')|delta u|^2
                                  <=C m_* min(eta_w^2,1).      (FSO11)

For the actual bounded row, define `N_i^w=K_r*(q_w rho_i)`,
`N=N_0+N_1`, `W=N_1-uN`. All coefficients here are still at the
original sender; q_w can be arbitrarily measurable. Since
`N_i<=q_1 P_i`, FSO11 proves

    D_q=integral integral N^w(delta u)^2dy nu(dw)<=C m_*/r.
                                                               (FSO12)

The covariance current is absolutely finite as well. Use

    delta W=delta N_1-u' delta N-N delta u.

For each positive N_i, the elementary inequality

    (delta N_i)^2/(N_i+N_i')
                        <=2(sqrt(N_i')-sqrt(N_i))^2

and Hellinger contraction applied to the same finite prior
`q_w rho_i` give a bound `C min(eta_w^2,1)` for the integral on the
left. Cauchy--Schwarz with FSO11 and
`N_i+N_i'<=q_1(P+P')` then proves

    integral |delta W delta u|dy
                                  <=C m_* min(eta_w^2,1).
                                                               (FSO13)

Integration in the full mark measure proves absolute finiteness
`|X_q|<=C m_*/r`. No derivative of q and no physical density is
used. The physical paired formula is consequently the genuine
finite identity `J_q=D_q+X_q`, rather than a subtraction of two
infinite quantities. Alternatively its absolute paired bound
follows directly from the first inequality of FSO9 and bounded
Brier first variations.

## 4. Full stable receiving tails and the fine face

For every `0<beta<sigma`, the observer has

    E|Y_1|^beta<infinity.                               (FSO14)

One direct proof uses FSO5: the conditional Gaussian beta moment is
at most `C (tr C_S)^(beta/2)<=C S_1^(beta/2)`.
The subordinator has every positive moment p<b, as follows from
`x^p=c_p integral_0^infinity (1-exp(-tx))t^(-1-p)dt`
and its displayed Laplace transform. This proves FSO14, including
the actual stable tails rather than a truncated surrogate.
Thus the normalized noise tail outside radius R is at most
`C_beta R^(-beta)`.

Use the unchanged EMB31 exponential weight, mass term A=16,
tau=1/2, and small fixed theta chosen at the coarse face. Choose
`0<a<=q_0/8` in FSO1. Its exact full stable shape debit is

    D_copy=integral integral a P(delta u)^2dy nu(dw)
                                                   <=D_q/8.    (FSO15)

All of EMB7--13 therefore remain valid verbatim with K in place of
G. The actual product/source tests have bounded first variations
and backprojection derivatives by the L1 bounds proved above.
The original true-box receiving payment is unchanged.

At the coarse face, K_T's positive compact lower bound gives a
uniform bare overlap e_0>0. Choose theta after this observer exactly
as in EMB14. At the fine face use the same good-source separation,
`r_f=alpha^(sigma K)` and `R_noise=alpha^(-K/2)`. FSO14 replaces
the tempered tail by `C alpha^(beta K/2)`. Therefore

    E(T-r_f,r_f)
       <=C[alpha+alpha^(theta K/16)+alpha^(beta K/2)]+o_j(1).
                                                               (FSO16)

Every exponent is positive for fixed K,theta,beta. The full mass-
padded fine upper bound is still A m_*+o(1), strictly below the
coarse lower bound after the fixed theta choice.

## 5. Relative derivatives and the full velocity receiver

The observer also admits a direct comparison with the already verified
TKH noise. In the same terminal/free chart, split its deterministic
age-s mark row exactly as

    a=(a/2) exp(-|w|/s^(1/sigma))
                       +[a-(a/2) exp(-|w|/s^(1/sigma))].       (FSO17)

Both terms are nonnegative Levy rows with the same injection D_s.
The second is between a/2 and a. Their independent additive laws
therefore give the exact convolution factorization

    K_r=G_r^(a/2)*H_r,                                  (FSO18)

where G is the genuine TKH kernel and H is a probability law. This
follows either by adding their characteristic exponents or by
independent Poisson constructions. It is not a decomposition of the
actual rough physical law. Every pointwise scaled relative derivative
bound for G passes to K: integrate `|partial^gamma G|<=C_gamma G`
against the positive H. In particular, TKH's relative derivatives
through order two, with the same kinetic scaling, hold for K. This
also gives an alternative justification of FSO12--13. The proof in
Sections 2--3 does not depend on this extra fact.

The velocity marginal g_r is the ordinary isotropic stable density.
It obeys the full receiving estimate

    g_r(w)<=C r |w|^(-d-sigma),  w!=0.                  (FSO19)

Here is a direct bound consistent with Section 2. Its Gaussian
mixture variance S_r has tail
`P(S_r>u)<=C min(1,r u^(-sigma/2))`, because
`(1-exp(-1))P(S_r>u)<=E[1-exp(-S_r/u)]`. For `R=|w|`, split the
variance into dyadic intervals below and above R^2. Below R^2, on
`2^(-j-1)R^2<S_r<=2^(-j)R^2`, the Gaussian density is at most
`C R^(-d) 2^(jd/2) exp(-c 2^j)`, and the tail bound at the lower
endpoint supplies `C r R^(-sigma)2^((j+1)sigma/2)`. Summation
gives `C r R^(-d-sigma)`. Above R^2, the interval
`2^j R^2<S_r<=2^(j+1)R^2` costs at most
`C R^(-d)2^(-jd/2) r R^(-sigma)2^(-j sigma/2)`, also summable.
Using a bound exceeding one for an interval probability is harmless.
This proves FSO19 at every nonzero receiver, including small R.

Consequently both load-bearing observer premises of NVD31 are valid
for K: the same scaled relative derivatives, and the full marginal
receiver domination by the original stable tail. Its actual field
receiving bound, small-mark payment, bit replacement, and reduction
to the spatial covariance therefore hold with this full stable
observer as well, with the same polynomial-floor limiting order.
No physical receiving coefficient is moved away from its sender.

## 6. Conditional scope

The complete unchanged-law current is now

    dE_A >=[X_q+(1/2)D_q+S_N+(1/2)S_Phi]dt-dR_box^A,

with the genuine full stable K_r and full physical row. Its exact
remaining sufficient signed condition is EMB16 computed with this
observer. No sign for X_q has been obtained.

The current and face proof in Sections 1--4 requires neither a pointwise
physical transition density nor a uniform logarithmic derivative of
the stable observer. Section 5 separately proves that derivative bound
and uses it for the NVD consequence. The
Gaussian subordinator mixture is solely a proof of properties of
the independent reference noise. It is not assigned to the rough
physical generator, and it does not imply an Lp density for that
physical law.

Provenance: EMB31 v1, `root_exponential_mass_padded_shared_current.md`,
blob `fccaa59496b2f27bb6c799f25835a34772820041`; its exact CPB/NFC/NPR
sources and limiting order are retained. The additional derivations
here are FSO6--13 and their use to justify the full stable observer
and FSO16. Prior additive stable-kernel constructions are credited
in TKH29 and TBI; no novelty is claimed for the subordination identity
itself.

Version 1 (`683c7535c2e69261ecf3f1c7a16330c3ba92b298`) is retained
in `../versions/root_full_stable_observer_mass_padded_current_v1.md`.
Version 2 adds only Section 5: the exact TKH convolution factorization,
the full stable velocity marginal bound, and their explicit NVD
consequence. The current and face proof of version 1 is unchanged.

Version 2 (`a780613890a6940da3722fef03645527c2a8dadc`) is retained
in `../versions/root_full_stable_observer_mass_padded_current_v2.md`.
Version 3 makes only the scope sentence in Section 6 precise: the
current proof avoids a pointwise logarithmic derivative, while the
additional NVD consequence uses the bound proved in Section 5.
