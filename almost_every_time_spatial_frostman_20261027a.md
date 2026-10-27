# Almost-every-time spatial Frostman bounds from the moving-tube estimate

Date: 2026-10-27. Author: `/root/final_geometry`.
Status: complete auxiliary deduction from the inherited TVB estimate.
It rules out thin spatial sections, but gives no spatial density or overlap.

Input read in full: `terminal_velocity_barrier.md`, frozen Git blob
`46ebd30b42b974c06cb65a1b933ec09c62d2e3bf`, specifically TVB2 and TVB6.
That proof uses actual predictable even stable characteristics and bounded
smooth test martingales. Its stated concentration-function consequence
applies to the actual residual law in LSP, without requiring a phase density,
Markov uniqueness, or coefficient continuity.

## ATF1. An integrable random-in-time Frostman constant

Fix one actual law on [0,T], 0<T<=1, satisfying the original stable upper
and lower bounds, and fix a unit vector e. Let nu_t be the one-time law of
X_t and put

    c(t,r)=sup_(a in R) nu_t{x:|e.x-a|<r}.

TVB6.6 gives structural C and theta>0 such that

    integral_0^T c(t,r)dt<=C r^theta,       0<r<=1.       (ATF1.1)

Measurability may be implemented by rational centers and a doubled radius,
as in TVB6.6. This changes only the constant. Choose any 0<eta<theta and
define a measurable majorant

    F_eta(t)=C_0+sum_(n>=0) 2^(n eta) c(t,2^(-n)).       (ATF1.2)

Use rational-center versions if needed. Tonelli and (ATF1.1) give

    integral_0^T F_eta(t)dt
               <=C_0 T+C sum_(n>=0)2^(-n(theta-eta))<infinity. (ATF1.3)

Therefore F_eta(t) is finite at almost every physical time. For such times,
dyadic interpolation and monotonicity in r imply, simultaneously for EVERY
center a and every 0<r<=1,

    nu_t{x:|e.x-a|<r}<=C_eta F_eta(t) r^eta.             (ATF1.4)

In particular every spatial ball of radius r has at most this mass, since
it is contained in a corresponding projected slab. The same holds for each
unnormalized initial-tag sublaw, because it is dominated by nu_t. Normalized
tag laws only introduce the inverse of their fixed positive tag probability.

The constant in (ATF1.4) is allowed to depend on t through F_eta. Its integral
is controlled. No unjustified supremum in t has been taken. This deduction
is stronger than merely saying that deterministic moving curves have zero
occupation; it still has an exponent below the spatial dimension.

## ATF2. Arbitrary moving thin spatial sections have zero occupation

At a time where (ATF1.4) holds, every Borel set A in R^d with zero eta-
dimensional Hausdorff measure has nu_t(A)=0. Indeed cover A by countably
many balls of radii below one, sum (ATF1.4), and take covers with arbitrarily
small total sum of radii^eta. No regularity of A or uniform cover complexity
is required.

Intersect the full-time-measure sets above over a countable sequence
eta increasing to theta. It follows that for almost every t, nu_t charges
no Borel spatial set of Hausdorff dimension strictly less than theta.

Consequently, if E is any Borel subset of (0,T) x R^d whose spatial section
E_t has Hausdorff dimension less than theta for almost every t, then

    E integral_0^T 1_E(t,X_t)dt=0.                       (ATF2.1)

The section bound can vary with t and E may move arbitrarily measurably.
Only the stated Borel measurability and the almost-every-time dimension
condition enter the final Fubini step. The argument also applies when the
small dimension condition is imposed on the scalar projection e.E_t.

Thus both sides of an exact LSP conserved label must have spatial sections
of dimension at least theta at almost every observation time, since both
tag probabilities stay positive. They may still be mutually singular,
dense sets of much larger dimension. No contradiction with LSP is claimed.

## ATF3. Fixed finite Gaussian resets do not invalidate this restriction

The same conclusion holds after FGR adds a FIXED finite reset rate q,
with constants depending on q. Here is the needed extension of TVB's input.
The marked reset clock is Poisson. Decompose a deterministic terminal
velocity-slab event into the no-reset branch and the branch of its last
reset at s. After each reset the terminal-slab barrier is uniform in its
receiving velocity. The exact no-reset change of law leaves the original
even K component. Hence, with a the TVB terminal exponent,

    P(|e.V_t-b|<r)
      <=C min(1,(r^sigma/t)^a)
         +C q integral_0^t min(1,(r^sigma/(t-s))^a)ds
      <=C(1+q) min(1,r^(sigma a)t^(-a))                  (ATF3.1)

for 0<t<=T<=1, after enlarging the constant. The receiving Gaussian need
not be differentiated; this bound is uniform in its mean and covariance.

For the velocity excursion over a short interval of length h, the original
K component has its usual C h eta^(-sigma) bound. The event of any reset
costs at most qh, regardless of the receiving mark size. Thus TVB6's time-pair
argument gains only qH and a constant factor1+q in its right side. With its
same choices H=r^(1/4), h_0=r^(1/2), eta=r^(1/[8(1+sigma)]) and initial-time
discard a_0, the added qH term is absorbed in C_q r^theta. TVB's theta is
smaller than1/8, whereas this term contributes exponent1/8 after the square
root. The resulting concentration-function estimate is again (ATF1.1),
with C_q in place of C.

All later deductions are unchanged. The constants are NOT uniform as
q tends to infinity. This restriction therefore cannot be used to transfer
an exact Borel label through the fast-reset limit in FRF. It supplies a
geometric limitation on each fixed actual law, not the outstanding uniform
noisy-label trace.
