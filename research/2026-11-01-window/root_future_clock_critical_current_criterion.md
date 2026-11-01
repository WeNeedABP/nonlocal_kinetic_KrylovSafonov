# A precise remaining current criterion after the actual clock payments

Date: 2026-11-01. Author: `/root`.
Status: conditional closing criterion, not a proof of its current premise.
It records the actual family, the sufficient bound, and the limit order.

## FCC1. Inputs and actual family

Use one GMS/DBP reduced law, its finite accepted A-source channels,
and the fresh disjoint B/REST categorization of PRV. The original law
and A acceptance do not read the fresh B/REST seeds. Keep the fixed
rational velocity observation p_R. Retain only the future B time/q
clock on (s,s+ell], as in FCL and the finite-band chronology FWC.
Full-clock conditioning is only an intermediate martingale device.

At each fixed h>0 and spatial base blur epsilon>0, let F_(h,ell,epsilon)(s)
be the regularized perspective entropy of the terminal-Doob pair
at (s,s+ell), averaged over that future clock. Let P_(h,ell,epsilon)
be its SIGNED physical velocity spatial current. This is the current
from the physical velocity posterior, including the rational and
Gaussian observation flux corrections; it is not P_R alone.

The audited TSO/PRV/RFS assembly, with the weak chronology and positive-
blur clock passage, gives on the actual fixed-lag time interval

    P_(h,ell,epsilon)=partial_s F_(h,ell,epsilon)
                         +F_(h,ell,epsilon)/h+E_(h,ell,epsilon),
    ||E_(h,ell,epsilon)||_(TV)<=C_T/h.               (FCC1)

The constants are uniform in epsilon and sufficiently small ell.
The statement uses the stated bounded-q/moment reduction, not original
full-tail second moments. Signed errors may be finite measures.

FWC provides good fixed-lag traces for almost every ell after each
fixed q cutoff has been chosen. A legitimate sequence is: choose
a_j->0, fix Q_j=Q0 a_j^(2/sigma), and choose a good
ell_j in [a_j,2a_j]. The comparable-scale RFS/DGI estimates remain
uniform. No cutoff is differentiated as a hidden function of lag. All Q_j are restrictions of ONE master fresh B channel, with the original path and the finite A labels/acceptance unchanged. Thus the physical old/recent pair is the same for every j.

## FCC2. One sufficient signed upper bound

Fix 0<T0<T inside the realized horizon. Start the recent population
at time0 with Z_h(0)=0, as in the source construction. Suppose that,
for every sufficiently small h, there is a sequence of good lags
ell_j->0 and positive base blurs epsilon_j->0 for which

    limsup_j integral_0^T0 P_(h,ell_j,epsilon_j)(s)ds<=C/h. (FCC2)

The bound is on the signed integral. An absolute-current bound is
stronger and is not required. The initial RIGHT trace is paid, rather
than inferred from an isolated time-zero formula. Write K_ell for
C min(ell/h,1). Convexity and the positive future remainder imply

 F(s)<=C N_h(s) log(1+2/h)+C M_s psi(C K_ell).

The actual zero-initial recent source has N_h(s)<=C s/h. At fixed h,
positive blur gives P in L1, while FCC1 and the cap give a BV entropy
representative. Its right trace therefore obeys
F(0+)<=C M_0 psi(C K_ell), uniformly in blur, and tends to zero as
ell->0. Its final left trace is nonnegative. This also handles an
interior distributional identity without assuming an initial derivative.

Integrate FCC1 between trace times0 and T0 (or take permissible
nearby time traces and pass using their actual entropy representatives).
Since the final entropy is nonnegative,

    (1/h) integral_0^T0 F_(h,ell_j,epsilon_j)
       <=integral_0^T0 P_(h,ell_j,epsilon_j)
                           +F_(h,ell_j,epsilon_j)(0)+C_T/h.  (FCC3)

FCL's common-observation convergence and the uniform fixed-h cap
identify the entropy limit with the UNLABELLED physical rational
entropy D_h(s). The same argument works along simultaneous sequences
whose spatial blur and future covariance vanish: the positive prior
perturbation vanishes uniformly, and the common observation is an
approximate identity. Thus FCC2--3 imply

    integral_0^T0 D_h(s)ds<=C+C_T,                  (FCC4)

uniformly for small h. This contradicts any RSE/TCP source restriction
whose unlabelled rational recent-base entropy diverges on that strip.
Such a source restriction must be the one actually supplied by the
saved singular-source reduction; an arbitrary new source cannot be
substituted.

No convergence of P itself to a zero-blur current was used. A sequence
of signed upper bounds suffices. Conversely, fixed-positive-blur
estimates whose constants diverge with blur do not imply FCC2.

## FCC3. Exact unpaid part

The actual state, terminal source, bare incoming Palm, and bounded
Gaussian-response terms have paid constants in FCC1. The coefficient
of F/h is ONE. Neither the entropy-value diagonal limit, Gaussian or
Student amplitude comparisons, nor static heat Bregman gain establishes
FCC2. Hidden-clock cancellation also retains the physical-current
obligation. An estimate proving FCC2, or a valid strict entropy
fraction in precisely this family, is the remaining substantive task
on this route. The unrestricted Holder target remains unresolved.
