# Backward prediction and finite velocity resets with no exit floor

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: auxiliary proof, author checked; independent audit requested.
The spatial-overlap obligation and full kinetic Holder target remain open.

Inputs: SPE's actual absorbed-record Markov state and its stopped
near-extremal estimate; the finite-channel argument of SPE; BPE/FRP's
binary error algebra. The parent requested the absorbed version. The
weighted-time Lebesgue subsequence argument below is a new proof of the
needed backward energy interface and avoids assuming continuity of a
record-dependent boundary payoff.

## ABR1. One fixed stopped transition and terminal observable

Use SPE's ONE SCI law, with full stable baseline, finite residual
proposals at fixed consistency cutoff epsilon, and stopping at the first
velocity exit from B_R. Its Markov state W is the phase while alive and
the permanent actual exit record afterward. The record includes the
exit time, pre/post phase and actual mark (or nonjump marker), and not I.
Use ghost self-loop clock marks after exit only to retain each finite
annulus's deterministic clock rate. The deterministic horizon T is not
an exit. Let S_(r,u) denote this absorbed-state transition.

Choose once and for all a bounded Borel terminal function 0<=phi<=1 on
the entire state space and define

    h_r(w)=S_(r,T)phi(w),  r<T;    h_T=phi.             (ABR1.1)

This is a common function of the observed state, not the hidden label.
It is jointly Borel from the explicit measurable SCI construction and
the measurable stopping/record map. On dead records it is simply phi
of that fixed record. On the live phase component it is a bounded
jointly Borel function of (r,y,v). No regularity at the boundary is
asserted or used.

For ANY joint starting law of binary I and W_a, continue with fresh
actual drivers independent of the initial record. Then

    h_r(W_r)=E[phi(W_T)|F_r],
    H(r):=E h_r(W_r)^2

is the second moment of a bounded martingale. Consequently H is
nondecreasing and, for a<=r<u<=T,

    H(u)-H(r)=E|h_u(W_u)-h_r(W_r)|^2.                 (ABR1.2)

The equality also holds with an already-dead part in the starting law.
That part stays fixed and contributes zero to every increment.

## ABR2. Interior backward energy without a smooth boundary payoff

At every r>a the live phase sublaw has a Lebesgue density p_r, by
domination by the full SCI phase law from its arbitrary live initial
distribution. The killed no-annulus transitions Q^L have diagonal
strong L1 continuity by SPE3. Fix a finite clock annulus A of rate
lambda_A and its live-to-live endpoint channel M_r^L.

Restrict the nonnegative square in (ABR1.2) to paths starting and ending
alive and having exactly one A event. Attach the source functions
1,h_r,h_r^2. Their normalized endpoint densities are

    (a_d,b_d,c_d)=(1/d)int_r^(r+d)
       (Q^L_(u,r+d))^*(M_u^L)^*(Q^L_(r,u))^*
                                      (p_r,p_r h_r,p_r h_r^2)du.

Thus, without any derivative on the absorbing record,

    [H(r+d)-H(r)]/d
      >=lambda_A e^(-lambda_A d)
         int[c_d-2h_(r+d)b_d+h_(r+d)^2a_d].            (ABR2.1)

At the common good times for M from SPE's countable dense-input
Lebesgue argument, all three densities converge in L1 to

    (a,b,c)=(M_r^L)^*(p_r,p_r h_r,p_r h_r^2).          (ABR2.2)

The remaining time-limit issue is different from SPE: h is a globally
specified backward function, not a ratio. Choose a strictly positive
integrable weight omega(z) on the live phase space. The bounded jointly
Borel map r -> h_r belongs to L1_loc(dr;L1(omega dz)). At almost every r
it is a right norm-Lebesgue point. There exists a sequence d_n down to
zero such that

    ||h_(r+d_n)-h_r||_(L1(omega dz)) ->0.              (ABR2.3)

After a subsequence this is a.e. convergence in phase, since omega>0.
Boundedness then gives convergence in the finite receiving measure
a(z)dz. Because 0<=b,c<=a and (ABR2.2) holds, the integral in (ABR2.1)
along this sequence tends to

    int[c-2h_r b+h_r^2 a]
      =int p_r(z)M_r^L(z,dz')|h_r(z')-h_r(z)|^2.      (ABR2.4)

No receiving ratio, positive lower density, or strong-Feller boundary
claim is used. Absolute continuity with respect to Lebesgue measure
of the receiving density is sufficient here.

Intersect these full-measure good-time sets with the differentiability
set of the nondecreasing BV function H. At such a time its difference
quotient has the same derivative along the selected d_n, so

    H'(r)>=int p_r(z) K_A(r,z,w)1_(v+w in B_R)
                                |h_r(z+(0,w))-h_r(z)|^2 dw dz.

The singular part of dH is nonnegative. Integrate this inequality and
exhaust nested clock annuli ON THE SAME h and actual law. Monotone
convergence proves

    int_a^b E Gamma_K^live(h_r)(W_r)dr<=H(b)-H(a),     (ABR2.5)

where Gamma_K^live is zero on dead records and on live states retains
only increments whose receiving velocity remains in B_R. To start at
a possibly singular initial law, first integrate from a+zeta; use
H(a+zeta)>=H(a), then let zeta decrease to zero. No continuity of a
boundary payoff or initial density is required. The case b=T follows
by increasing b to T and H(b)<=H(T).

## ABR3. Every modified starting law pays its own interior energy

For the arbitrary binary-labeled law in ABR1, put

    e_a=E|I-h_a(W_a)|.

Binary linearity and the martingale property give, for all r in [a,T],

    E|I-h_r(W_r)|=E[I+(1-2I)h_r(W_r)]=e_a.           (ABR3.1)

Combining (ABR2.5) with 0<=h<=1 gives

    int_a^b E Gamma_K^live(h_r)(W_r)dr
      <=E[h_b(W_b)^2-h_a(W_a)^2]
      <=E[h_a(W_a)(1-h_a(W_a))]<=e_a.                 (ABR3.2)

This is an energy bound on the NEW law itself. It makes no domination
comparison with the original posterior occupation. The record part is
unchanged and introduces no extra source, reset color, or exit error.

For the original binary experiment choose phi=eta_T, the posterior on
the FULL stopped record at T, with one bounded Borel extension to all
states. Markov Pythagoras gives the sharper original-law bound

    int_s^T E Gamma_K^live(h_r)dr<=R(s)-R(T),          (ABR3.3)

since H(T)-H(s)=E Var(eta_T(W_T)|W_s)<=R(s)-R(T).
At the original starting time the binary error is exactly

    e_0=E|I-h_0(W_0)|=2(EI-R(T))<=2delta             (ABR3.4)

by SPE1. There is NO exit-probability term. If subsequent resets reach
a record that was originally null, phi still has its fixed bounded
extension there; every martingale and error identity remains valid.
No equality of original and reset posteriors is assumed.

## ABR4. Genuine complete velocity refresh, remaining alive

Let U_r be a common reset kernel, identity on dead records, that maps
every live state to a live state at the same position and time. Require

    int|g(w')-g(w)|^2 U_r(w,dw')
                                  <=C Gamma_K^live(g)(w). (ABR4.1)

For example choose 0<r_0<R and replace EVERY live velocity by an
independent uniform point of B_(r_0). All live source velocities belong
to B_R and all reset endpoints remain live. The increment density is
bounded by |B_(r_0)|^(-1), supported where |increment|<=R+r_0. Hence
(ABR4.1) holds globally with

    C=(R+r_0)^(d+sigma)/(lambda |B_(r_0)|).           (ABR4.2)

There is no source-tail error and no artificial exit record. This reset
forgets the entire live velocity while preserving position. It is
independent of I.

Choose one reset time uniformly and independently in a deterministic
block [a,b] of length L, run the original absorbed transition before
and after the reset, and retain the original label I. The original
binary error is preserved on each actual continuation. Its only change
is

    E[(1-2I)(h_tau(W_tau^post)-h_tau(W_tau^pre))].

Sampling the entire unreset block first, (ABR4.1), (ABR3.2), and Cauchy
give the changed-law endpoint error

    e_b<=e_a+sqrt(C e_a/L).                            (ABR4.3)

This construction explicitly retains every actual geometric exit;
dead records simply ignore the scheduled reset.

## ABR5. A fixed finite intervention design is paid without an exit floor

Partition [0,T] into m positive-length blocks L_j. In each block use
one independently timed live-to-live reset with domination constant
C_j and continue the SAME absorbed SCI transition between resets.
Starting with E_0=2delta, define

    E_j=min(1,E_(j-1)+sqrt(C_j E_(j-1)/L_j)).           (ABR5.1)

Induction, applying ABR3 on every new law, proves

    E|I-eta_T(W_T^modified)|<=E_m.                     (ABR5.2)

For fixed m, L_j and C_j this tends to zero with delta. As in FRP,
one may use E_m<=A_m(2delta)^(2^(-m)), with
A_0=1 and A_j=(1+sqrt(C_j/L_j))sqrt(A_(j-1)). A growing number of
interventions is not covered by a uniform vanishing conclusion.

The common terminal predictor remains the ORIGINAL eta_T, including
its exit-record component. If the two modified terminal laws had a
common submeasure of mass o, their average binary prediction error
would be at least o/2: on the common part the low and high errors sum
to one. Thus (ABR5.2) forces o<=2E_m. A structural positive common part
would therefore contradict sufficiently small original delta.

No such common-part lower bound is proved here. In particular, dead
records may preserve the branch, and a live velocity refresh does not
itself mix position. The concrete gain is that arbitrary FIXED finite
designs of complete live velocity refreshes can now be examined while
all their changed-law energy costs and original exits are paid, with
no O(T) exit-probability floor. Spatial mixing after those interventions
remains the next mathematical obligation.
