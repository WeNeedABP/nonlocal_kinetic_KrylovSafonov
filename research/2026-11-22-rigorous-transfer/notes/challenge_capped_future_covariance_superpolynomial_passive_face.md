# Capping future variance marks preserves passive cancellation and improves the face

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **CFC35**.
Status: proved proposed corollary of RFC35; independent audit requested.
The true-killing and native field-reaction gates are unchanged.

## 1. Exact same priors and a bounded scaled future mark

Use RFC35,
`challenge_revealed_future_covariance_passive_entropy_clock.md`,
exact **524d3a50674e1c80bc045485cf6184657991ed2b**, independently
audited at **1e01d38a0dbc72c775dad1bc0f573cc31b89bdc7**.
Retain its passive actual colored laws, the strict constant floor
c=a/2, its free-coordinate jump map L_s=(-s I,I)^T, and an
independent Poisson random measure with intensity

                ds m_c(da),       m_c(da)=C c a^(-1-beta)da,
                beta=sigma/2 in (0,1).                         (C1)

Fix A>0. For each terminal parameter T set

    b_T(s,a)=min(a,A(T-s)^(1/beta)),
    Gamma_(t,A)^T=int_(t,T) int_0^infinity
                      b_T(s,a)L_sL_s^T N(ds,da).               (C2)

The cap depends on the mark's own absolute time s and the fixed T,
not on the current lower endpoint t or on an actual physical source.
Thus varying t removes exactly its boundary Poisson contributions;
it does not differentiate the marks remaining at later s. This
distinction is essential.

The revealed entropy is

    mathcal E_(T,A)(t)=E_N F_p(Gamma_(t,A)^T;mu(t)),             (C3)

with the SAME passive priors and the entropy evaluated before the
future covariance is averaged. The capped covariance is still finite
and positive definite almost surely.

## 2. Passive constant-floor cancellation remains exact in the required direction

The future-removal derivative is minus the covariance generator

    B_(t,A)F(Gamma)=int [F(Gamma+b_T(t,a)L_tL_t^T)-F(Gamma)]
                                                               m_c(da). (C4)

RFC's concavity comparison gives passive floor current at least
the corresponding generator with the full a in place of b_T(t,a).
Since 0<=b_T(t,a)<=a and F_p is nondecreasing in covariance,

                         J_c(Gamma)>=B_(t,A)F_p(Gamma).         (C5)

The surplus is nonnegative. It is therefore legitimate to cancel
the actual capped future-removal current. No capped physical row
is used; the ACTUAL physical floor retains all stable marks.
The remaining rough-row current is exactly the same GFC remainder
as in RFC.

## 3. Inverse clock and association

The covariance in C2 is still a sum of independent positive
semidefinite contributions. RFC's Poisson association proof applies
unchanged to the increasing F_p and decreasing kappa_t^sigma.
We need only recheck the inverse moment.

Put tau=T-t and choose two separated intervals of lengths comparable
to tau, both a fixed fraction of tau away from T. On these intervals
the cap threshold is at least A c_1 tau^(1/beta). Retain only variance
marks a<=A c_1 tau^(1/beta), where the cap is inactive. Their masses
S_1,S_2 are independent truncated-stable sums. The same kinetic
quadratic-form estimate as RFC12 bounds

             kappa_t(Gamma_(t,A)^T)^sigma
                          <=C min(S_1,S_2)^(-beta).             (C6)

After scaling S_i by tau^(-1/beta), their laws are fixed truncated
stable laws, with positive parameters depending only on A,c,d,sigma
and the chosen interval fractions. Their Laplace exponent grows
at least C z^beta for sufficiently large z: restrict its variance
integral to a<=1/z, which lies below the fixed positive truncation
threshold. The positive Laplace formula for negative moments then
gives every negative moment. In particular

           E kappa_t(Gamma_(t,A)^T)^sigma<=C_A/tau.             (C7)

Consequently the same actual passive clock inequality holds:

             d mathcal E_(T,A)/dt
                      >=-p gamma_A mathcal E_(T,A)/(T-t).      (C8)

Its constants are independent of the prior, p, and any support
separation. They may depend on the FIXED cap amplitude A. No claim
that gamma_A tends to zero with A is made.

## 4. All scaled covariance moments and the improved fine face

For T in a fixed bounded interval, |L_s| is bounded. Define the
total capped scalar variance V_(t,A) by omitting L_sL_s^T from C2.
The substitution s=t+tau u, a=tau^(1/beta)b shows that

    tau^(-1/beta)V_(t,A)
       has the law of int_(0,1) int min(b,A(1-u)^(1/beta))
                                               N_0(du,db),     (C9)

where N_0 has the fixed intensity C c du b^(-1-beta)db. This
positive random variable has exponential moments of every fixed
order. Indeed its jumps are at most A, and the integral of their
sizes is finite:

    int_0^1 int_0^infinity min(b,A(1-u)^(1/beta))
                                          b^(-1-beta)db du<infinity.

For theta>0, `exp(theta z)-1<=theta exp(theta A)z` on [0,A]
proves finiteness of its Poisson exponential formula. In particular
for every m>0,

                    E||Gamma_(t,A)^T||^m<=C_(A,m,T) tau^(m/beta). (C10)

Suppose the two passive supports have one fixed positive separation
delta, as in RFC Section 6. The same conditional Gaussian bound is

    F_p(Gamma;mu(t))<=C_d^p M exp[-c p delta^2/||Gamma||].       (C11)

For any m>0, `exp(-x)<=C_m x^(-m)` and C10 give

                  mathcal E_(T,A)(t)
                         <=C_(A,m,p,delta,T) M tau^(m/beta).   (C12)

Thus the revealed fine face decreases faster than EVERY prescribed
power at each fixed separated-support stage. This is stronger than
the full-subordinator order-tau face in RFC, because no individual
future variance jump exceeds its intrinsic remaining-time scale.
The physical stable tails have not been removed: they are retained
in C5 and only give an additional nonnegative passive reserve.

The coarse covariance law is positive definite and has positive
probability in a compact set of positive matrices. Initial colored
mass in a fixed ball therefore gives a positive coarse entropy,
uniform over a fixed terminal-time interval, just as in RFC.

## 5. What this does and does not change

For a conservative passive population, C8 and C12 exclude a fixed
positive separation for ANY finite p gamma_A; no small-clock
threshold is needed in that source-free conclusion.

With a true killing measure, a small-power Euler derivative remains
unbounded. This note supplies no estimate of that source by its
ordinary mass. With a bounded-gradient entropy, terminal-time
averaging still requires the actual removal-clock weight to be
integrable uniformly in the support gap; a fast fine face alone
does not establish that requirement.

For FPC or PNS field colors, the original field material/jump-chain
and cross terms still prevent replacing their completed constant
floor by the passive J_c in C5. The capped observer does not cancel
those terms. A comparison of that precise difference with the
same-law gray-height derivative remains a separate obligation.

All limits can be taken in the fixed-regularization, finite terminal
band order of RFC; C7 provides the needed inverse moments, C10 the
positive moments, and the full physical receiving tails remain in
the original row throughout. No native target conclusion is claimed.
