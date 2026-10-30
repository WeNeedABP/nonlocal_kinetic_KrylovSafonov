# Independent audit of time-erased minorization and stationary overlap

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `scalar_uniform_time_erased_minorization.md`, frozen Git blob
0e5f43bceb9c9a246216dde257a026596339b993.
Outcome: **NO_GAP_FOUND** in UTM1--6. This audit uses the previously
reconstructed SAE actual-law noise/receiver argument; it does not infer
a time-retaining minorization or an ancient stationarization theorem.

## 1. The first-exit modification really bounds the whole selected path

The predictable indicator 1_(t<=eta) is left-continuous and adapted even
when eta is an inaccessible jump exit. At its first selected point tau
the entire earlier path is in the compact departure box. If tau=eta is
an exiting velocity jump, its PRESTATE is still in the closed box and
the accepted mark is bounded by B. Thus |X_tau|<=K0 and
|V_tau|<=K0+B; the received overshoot has not been discarded.

The conditional actual-law velocity-noise maximal estimate gives exit
probability at most one quarter before h/2. The previous selected-point
probability is at most qh/2<=one quarter. The first-count compensator
therefore gives qh/4 exactly as stated. This is a union bound; no
independence of those events is used.

After the receiver, apply the SAME conditional maximal estimate to
V_(tau+s)-exp(-beta s)V_tau. With conditional probability at least 3/4
its supremum is at most one. Its contribution to X_h is then at most h,
which is at most r/8. The accepted deterministic endpoint error is at
most A(h-tau)d<=r/8. Therefore the terminal point is inside the target
interval. On that same event the explicit bounds on V and X in UTM2
give the asserted uniform speed bound L; the pre-birth part is also
covered by that L. The resulting probability is at least 3qh/16, so
the stated smaller p=qh/8 is valid.

Both choices of target use common constants by enlarging B and shrinking
q. Allowing an F_0-measurable choice between those two targets preserves
the conditional argument. It is not conditioning on a future event.

## 2. A primitive crossing pays arbitrary measurable sets

For E subset [-R,R], Phi_E is bounded and one-Lipschitz. Its values on
the left and right target intervals are respectively zero and |E|.
Choosing the side opposite Phi_E(X_0)'s half-range makes the endpoint
change at least |E|/2. The pathwise area-formula chain rule, already
checked in the SAE audit, gives

    |Phi_E(X_h)-Phi_E(X_0)|
          <=int_0^h 1_E(X_t)|V_t-kappa X_t|dt.

On the bounded-speed event this forces occupation at least |E|/(2L).
Multiplying by its conditional probability proves UTM1 with p/(2L).
There is no interval approximation of E, density-point assumption, or
endpoint lower bound on E. Increasing the observation duration from h
to T only increases occupation. This proves the stated uniformity over
all Borel target sets and all retained pasts.

## 3. The all-order stationary moment argument uses the joint kernel

For velocity, the deterministic convolution weight exp(-beta u) has
finite sigma-power integral. For position the joint mild weight A(u)
satisfies A(u)<=C(1+u)exp(-c u), so its sigma-power integral over the
whole half-line is finite too. The even transformed-jump split gives
uniform p-moments of both stochastic convolutions for every 0<p<sigma.

The initial terms exp(-beta t)V_0, exp(-kappa t)X_0 and A(t)V_0 tend
to zero in probability without any initial moment assumption. The
stationary endpoint laws therefore are the weak limits of the bounded-
moment stochastic convolutions. Lower semicontinuity proves UTM4.1.
This argument is valid below p=1 because it never applies Minkowski
to the time integral of V. The resulting structural compact box with
stationary probability at least one half is justified by Markov's
inequality with, for example, p=sigma/2.

## 4. Stationary density lower bound and Bayes-risk gap

One-time stationarity alone gives
pi_X(E)=E int_0^1 1_E(X_t)dt. Restrict the initial expectation to the
structural compact box and use UTM1. This yields the structural local
measure domination pi_X>=c_R dx. The supplied SOA absolute continuity
then gives the stated almost-everywhere density lower bound.

Two stationary laws with the same structural tuple have a common
spatial component of mass at least 2R c_R on [-R,R]. For bit priors,
the exact posterior variance integrand is ab/(a+b), where
a=p0 r0 and b=p1 r1. The inequality ab/(a+b)>=min(a,b)/2 gives
R c_R min(p0,p1), with exactly the factor in UTM5.4. Independent
observation noise cannot improve a posterior squared-error estimator,
so its risk is at least this amount as well.

## 5. Scope of the conclusion

UTM1 is a lower bound for a time-ERASED measure. The proof does not
control a different measurable target E_t at each physical time. The
stationary step uses precisely the equality of all one-time conditional
phase laws; averaging arbitrary tagged laws can lose the decoder and
does not meet this condition. The source retains that distinction and
makes no unrestricted target claim. No substantive gap or correction
was found.
