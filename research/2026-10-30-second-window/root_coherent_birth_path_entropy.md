# Coherent Gaussian path observations at a stable birth germ

Date: 2026-10-30. Author: /root. Status: complete auxiliary proof, independent review requested. The exact unrestricted target remains unresolved.

This strengthens the inherited NPE comparison from a terminal observation or separately compared dyadic ages to ONE law of the entire observed path near a birth. The observation preserves the initial position and right velocity derivative. It does not disappear at any fixed positive age.

## 1. Exact theorem

Set sigma=2s in (0,2). Let P be an existing conservative kinetic semimartingale on [0,T], with X'=V, no continuous velocity martingale, zero drift in symmetric truncation, and predictable increment-even multiplier

    lambda<=k_t(w)<=Lambda,   nu(dw)=|w|^(-d-sigma)dw.

The coefficient may depend on the full retained history. Let J be any initial information, including the initial phase if desired. Let P0 be the free scalar kinetic law with fixed multiplier a0>0, the same joint initial law of (J,X0,V0), and independent scalar noise.

Fix a smoothing exponent

    1<H<1+1/sigma

and epsilon>0. Attach an independent standard d-dimensional Brownian motion B, and observe the continuous path

    Y_t=X_t+epsilon t^(H-1/2) B_t,     0<=t<=T.          (CBP1)

Write Pobs and P0obs for the laws of (J,Y) under P and P0 respectively. There is C=C(d,sigma,lambda,Lambda,a0,H)<infinity such that

    KL(Pobs || P0obs)+KL(P0obs || Pobs)
             <= C epsilon^(-sigma) T^(1+sigma-sigma H). (CBP2)

In particular these two entire-path observation laws are mutually absolutely continuous. No initial or large-jump velocity moment is assumed.

Both observations preserve, almost surely,

    Y_0=X0,          lim_(t downarrow 0)(Y_t-Y_0)/t=V0. (CBP3)

The result is conditional on any initial retained history having the stated actual characteristics, with a uniform constant. It can therefore be integrated against actual Gaussian-birth kernels without replacing their histories by an invented Markov transition.

## 2. One time-dependent finite-rate scalarization

Put beta=H-1/2. Choose kappa such that

    0<=kappa<1/sigma,
    beta<1+kappa(2-sigma)/2.                            (CBP4)

Such a kappa exists precisely throughout the strict range used above: if beta<1 one may choose kappa=0; otherwise choose kappa strictly between 2(beta-1)/(2-sigma) and 1/sigma. At beta=1 choose any positive sufficiently small kappa.

For a constant rho>0 define r(t)=rho t^kappa, for t>0. Scalarize only marks |w|>r(t) on the given P law, producing Q with ratio a0/k on this set and ratio one elsewhere. The active intensity is bounded by a constant times

    integral_0^T r(t)^(-sigma)dt
          =rho^(-sigma)T^(1-kappa sigma)/(1-kappa sigma). (CBP5)

It is finite. Hence this is a strictly positive finite-rate likelihood, with unchanged initial law and bounded-ratio exponential moments. The even cutoff creates no compensation drift. The time integral of the annular compensation between the unit cutoff and r(t) is finite on this active region; its value is zero by oddness. No first moment of all large jumps is invoked.

The two path relative entropies obey

    KL(P||Q)+KL(Q||P)
         <= C_kappa rho^(-sigma)T^(1-kappa sigma).       (CBP6)

This is the usual finite-rate integral of k log(k/a0)-k+a0 and its reverse, each bounded by a structural constant times active rate. It also follows directly by taking expectations of the finite counting-process likelihood.

Under Q the large-mark measure on the deterministic time-dependent region has deterministic compensator a0 nu(dw)dt. Its exponential formula identifies it as a Poisson random measure relative to the retained filtration. This does not assert its independence from the original small future martingale.

## 3. The scalar proxy and its displacement

Let M be the actual compensated small-mark martingale on |w|<=r(t). On an independent extension add the scalar small-mark martingale M0 with multiplier a0 on that same deterministic region. The integral of r(t)^(2-sigma) over the finite horizon is finite. These small martingales are square integrable under P and Q, with

    d E[M]_t + d E[M0]_t <= C r(t)^(2-sigma)dt.

Let L be the actual large-jump sum on the complementary region. Define

    V*_t=V0+L_t+M0_t,             X*_t=X0+integral_0^t V*_u du.

Under Q the combined deterministic-region Poisson noises make (X*,V*) the full free scalar process, jointly with the unchanged J. It is not scalar under P.

Under either P or Q, the actual path minus the proxy satisfies

    D_t=X_t-X*_t=integral_0^t (M_u-M0_u)du,
    D'_t=M_t-M0_t for almost every t.                   (CBP7)

All initial values and large jumps cancel. The independent M0 remains independent after the P/Q change because that likelihood uses only the original path. With c=kappa(2-sigma), the martingale isometry gives

    E|D'_t|^2 <= C rho^(2-sigma)t^(1+c),
    E|D_t|^2  <= C rho^(2-sigma)t^(3+c).                (CBP8)

The constants include the finite beta-integral factors. These estimates hold in both directions of the likelihood.

## 4. A Cameron--Martin shift that pays every observation time at once

The observation noise is g(t)B_t with g(t)=epsilon t^beta. Conditional on the augmented actual/proxy path, the required Brownian shift is

    F_t=D_t/g(t),        t>0.

It is locally absolutely continuous, and

    F'_t=D'_t/g(t)-g'(t)D_t/g(t)^2.

Consequently, by (CBP8),

    E integral_0^T |F'_t|^2 dt
      <= C_(kappa,beta) epsilon^(-2)rho^(2-sigma)
                        T^(2+c-2beta).                (CBP9)

The power 2+c-2beta is strictly positive by (CBP4). This proves finite derivative energy almost surely under both augmented path measures. Such a locally absolutely continuous function has a finite trace at zero: its derivative belongs to L1 as well as L2 on a finite interval. Moreover (CBP8) gives E|F_t|^2<=C t^(3+c-2beta), which tends to zero. The trace is therefore zero almost surely. Thus F belongs to the Brownian shift space H0^1, not merely to a formal weighted derivative class.

For completeness, a deterministic F with F(0)=0 and integral |F'|^2 finite shifts Wiener measure to an equivalent measure, with both relative entropies equal to one half of this energy. Approximate F' by deterministic step functions. The independent Gaussian increment densities give likelihood exp(integral F' dB - (1/2)integral |F'|^2), of expectation one; its second moment is exp(integral |F'|^2). L2 convergence of the step derivatives therefore gives the limiting likelihood and its Gaussian entropy. The reverse shift is -F and has the same energy. This derivation is applied conditionally on the augmented paths, where F is deterministic and the Brownian observation is independent.

There is no entropy triangle. On the augmented space define the reference R with path law Q, added M0, and observation Y=X*+gB. Define Rhat using path law P, the same independent M0, and conditional observation Y=X+gB. The entropy chain rule is EXACT:

    KL(Rhat||R)=KL(P||Q)+(1/2)E_P integral |F'|^2,
    KL(R||Rhat)=KL(Q||P)+(1/2)E_Q integral |F'|^2.      (CBP10)

The conditional Gaussian translations are equivalent almost surely, and P,Q are equivalent, so the two augmented measures are equivalent. Their (J,Y) marginals are the two laws in the theorem. Data processing gives

    KL(Pobs||P0obs)+KL(P0obs||Pobs)
       <= C [rho^(-sigma)T^(1-kappa sigma)
          +epsilon^(-2)rho^(2-sigma)T^(2+kappa(2-sigma)-2beta)].
                                                               (CBP11)

This one estimate controls the sigma-field of the entire continuous observation path, and hence every finite, countable or measurable collection of its observation times.

## 5. Optimizing the cutoff and preserving the birth derivative

Take rho=epsilon T^(beta-1/2-kappa), with a structural multiplicative constant if desired. Both terms in (CBP11) have size

    epsilon^(-sigma)T^(1+sigma/2-sigma beta)
       =epsilon^(-sigma)T^(1+sigma-sigma H).

This proves (CBP2). The equality is a scaling calculation, not an asymptotic equivalence.

Since V is cadlag, the actual and scalar kinetic positions have right derivative V0 at zero. Brownian paths satisfy B_t=o(t^(1/2-zeta)) for every zeta>0, almost surely. Choose zeta<H-1. Then epsilon t^(H-1/2)B_t=o(t), proving (CBP3). This elementary Brownian bound can also be obtained by the Gaussian maximal tail on dyadic intervals and Borel--Cantelli.

The upper range H<1+1/sigma is essential to THIS proof. At the natural stable kinetic exponent the two requirements on kappa meet: finite active jump rate asks kappa sigma<1 while finite shift energy asks the opposite limiting inequality. No critical-endpoint impossibility theorem is asserted.

## 6. Precise gain, and what this does not prove

For epsilon=1, the entire observation-path entropy over a shrinking birth horizon T tends to zero as a positive power. The comparison retains the initial right velocity derivative and the initial spatial label, if included in J. It therefore pays a coherent right-germ comparison while preserving the fresh Gaussian velocity variable. This is stronger than summing marginal entropy estimates without a justified joint law.

It still compares two NOISY paths at positive times. Although the noise is o(t) at the initial endpoint, it is nonzero and rough at every positive time. The theorem neither makes the raw position paths equivalent, nor turns a Borel label evaluated at X_t into the same label evaluated at Y_t. The fixed observation exponent does not yield a power modulus for that label or for the singular normal field.

In particular, a Borel classifier can be unstable under the observation. NPE/RSE's denominator issue and the actual recent-source uniform-integrability obligation remain. A completed source-trace application would need an independently proved stability statement for the relevant trace or an event in the observation sigma-field whose probability contradicts the scalar reference. None is supplied by (CBP1)--(CBP3) alone.

Provenance: NPE in ../2026-10-30-window/scalar_noisy_position_relative_entropy.md supplies the finite-rate scalarization/proxy idea. The time-dependent cutoff, entire weighted-Brownian observation, simultaneous Cameron--Martin payment, optimized scaling and preserved birth derivative are proved here.

