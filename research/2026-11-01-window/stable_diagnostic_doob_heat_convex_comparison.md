# A one-sided Doob heat comparison with the actual past pair

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact common-heat comparison; independent audit requested.
It pays a future-source heat remainder and an old-denominator change.
It does not insert a strict coefficient into the physical current gate.

## DHC1. Common heat loss is convex in the numerator at fixed old measure

For a common mass-preserving Markov channel Q let

    L_Q(m,n)=H_psi(m,n)-H_psi(Qm,Qn)>=0.

Hold m fixed. Along a numerator perturbation z, its second variation is

    int z^2/(m+n)-int (Qz)^2/Q(m+n)>=0.             (DHC1)

The inequality is conditional Cauchy--Schwarz for the Markov kernel,
followed by mass preservation. Thus L_Q(m,.) is convex. The positive
Student observations below make the displayed calculation classical;
finite-cap approximation gives the same statement at zero numerators.
No convexity in a simultaneously changing old denominator is asserted.

For 0<eta<1 and b>=0, convexity therefore gives

    L_Q(m,eta n+b)
       <=eta L_Q(m,n)+(1-eta)L_Q(m,b/(1-eta)).      (DHC2)

## DHC2. A bounded-ratio population pays a full stable heat integral

Let the common background be the full-phase Student with
D=diag(S^2 I,R^2 I), optionally convolved with a fixed Gaussian.
For a unit phase direction e write A_e=e^T D^(-1)e. Common normalized
scores give J_psi(m,c)<=C mass(c)D^(-1). If c<=a_*m, its entropy is
at most mass(c)log(1+a_*). Hence for extra Gaussian covariance
tau q ee^T, holding the prior fixed throughout the addition,

    L_q^e(m,c)<=C_(d,a_*,tau) mass(c) min(q A_e,1). (DHC3)

For alpha=sigma/2 in (0,1),

    int_0^infinity min(q A_e,1) dq/q^(1+alpha)
                              =A_e^alpha/[alpha(1-alpha)].

The same upper bound holds for every fixed finite upper q cutoff.
No first-q moment that grows under rescaling is needed. This bound
uses bounded ratio for the large-q entropy cap, not a large-q Fisher
estimate extended beyond its useful range.

## DHC3. A bounded old addition has a matching absolute heat payment

Let 0<=d<=delta m with delta<=1, under the same common observation,
and keep recent n fixed. Put c=d/m and r=n/m. In any direction e,

    J_e(m+d,n)
       =int m/(1+c+r)
                    [partial_e r-r partial_e c/(1+c)]^2.

Common Student scores give |partial_e r|<=C r sqrt(A_e) and
|partial_e c|<=C c sqrt(A_e). Subtracting
J_e(m,n)=int m(partial_e r)^2/(1+r), the changed coefficient, cross
term and square term are bounded respectively by C delta N A_e,
C delta N A_e and C delta^2 N A_e, where N=mass(n). Therefore

    |J_e(m+d,n)-J_e(m,n)|<=C delta N A_e.           (DHC4)

All these bounds persist during an extra common Gaussian addition.
Also the old-denominator entropy defect lies in the interval

    -N log(1+delta)<=H(m+d,n)-H(m,n)<=0.

The difference of its before/after values has absolute value at most
N log(1+delta). Combine that large-q bound with the integrated Fisher
bound DHC4 to obtain

    |L_q^e(m+d,n)-L_q^e(m,n)|
                    <=C delta N min(q A_e,1).       (DHC5)

This does not use a false joint convexity of relative Fisher or of
heat loss in both populations. Stable q integration costs at most
C delta N A_e^alpha.

## DHC4. The complete actual Doob comparison

Use the actual physical past pair mu0,nu0 and Doob pair

    muD=mu0+d_old,  0<=d_old<=delta mu0,
    nuD=eta nu0+beta,  0<=beta<=a_*(1-eta)mu0,
    eta=exp(-ell/h),  delta<=C ell.

The same inequalities hold after the common observation. In the
independently resampled auxiliary-clock formulation, condition on the
ACTUAL clock first. These physical priors may depend on that actual
clock but are held fixed when an extra AUXILIARY Gaussian atom is
added. In particular beta is not changed by that outer q index.

Apply DHC2 at old denominator mD, use DHC3 for
beta/(1-eta)<=a_* mD, and then DHC5 to compare the past term's old
denominator with m0. With B=mass(beta), N=mass(nu0), this proves

    L_q^e(mD,nD)
       <=eta L_q^e(m0,n0)
                      +C[B+delta N]min(q A_e,1).    (DHC6)

After stable q integration the error is at most
C[B+delta N]A_e^alpha. Every loss in DHC6 is a COMMON observation
loss at the indicated actual prior. No incoming physical Palm prior
is replaced by a frozen auxiliary translation.

Average actual histories, clocks and physical current time. The exact
future-source mass formula from DST gives int B_s ds<=(1-eta)L, while
int N_s ds<=L. For the terminal direction e=(-ell theta,theta),

    A_e<=ell^2/S^2+1/R^2.

Choose the natural spatial Student scale S=ell^(1+1/sigma), at each
fixed lag, without differentiating this choice. Then A_e^alpha is at
most C(ell^(-1)+R^(-sigma)). Consequently

    L_tilt^D <= eta L_tilt^physical
        +C L[(1-eta)+ell][ell^(-1)+R^(-sigma)]      (DHC7)

after the displayed time/clock averaging. At fixed R and small h this
is an O_R(L/h) error, uniformly for every FIXED upper-q cutoff and
every stable order sigma in (0,2). For ell=c h and R=h^(1/sigma),
the same expression is still O(L/h). A finite angular measure is
included by integrating the uniform directional bound. The vertical
version has A_e=R^(-2) and is smaller.

## DHC5. Placement in chronology

DHC7 supplies a true one-sided eta comparison of terminal heat with
the SAME physical past pair, including the old-denominator correction.
It does not require a general heat-loss monotonicity claim. The strict
number eta, however, also appears in the leading entropy and Student
current through DST:

    F_D=eta F_physical+bounded defect,
    P_D,St=eta P_physical,St-shear_derivative(defect).

Only a specified shear-face integral pays that derivative. Dividing
an averaged Doob comparison by eta cancels the same factor from the
leading entropy/current terms. Nor does DHC7 identify a shear-averaged
physical current with its fine current-covariance value. The current
criterion and its fine chronological edge therefore remain open.

The observation scale in DHC7 is held fixed during every two-time or
covariance derivative. Using it as a varying lag path would require
the explicit changing-background derivative from PSC. No cutoff or
observation-parameter boundary is silently removed.

## DHC6. The large entropy cancels in both chronological defect equations

This cancellation can be checked before any inequality. Use IOC's
physical-current pair F0(s,t) and RDC's terminal-Doob pair FD(s,t),
with the SAME independent auxiliary observation clock and fixed
Student covariance. Actual future B labels are redundant for F0.
Let P0,PD denote their STUDENT currents. Group the exact physical
receiving-source/death term as -F0/h+E0, and the exact terminal
Doob weight term as -FD/h+E_D. Their two-time identities are

    partial_s F0=P0+C0-F0/h+E0+L_v^0,
    partial_t F0=-L_tilt^0,
    partial_s FD=PD+C_D-B_Palm+L_v^D,
    partial_t FD=-FD/h+E_D-L_tilt^D.                (DHC8)

C0 is the physical predictable-state contribution, with receiving
sources in E0. C_D is the actual Doob postweighted state contribution.
They are not identified. B_Palm is RDC's existing actual-clock prior
term. All equations have their established weak positive-observation
meaning; the covariance and clock cutoff are held fixed.

Set E=FD-eta F0 with eta=exp(-(t-s)/h). Since
partial_s eta=eta/h and partial_t eta=-eta/h, direct subtraction gives

    partial_s E=(PD-eta P0)+(C_D-eta C0)-B_Palm
                         -eta E0+(L_v^D-eta L_v^0),
    partial_t E=-E/h+E_D-(L_tilt^D-eta L_tilt^0).    (DHC9)

The entire potentially large F0/h cancels in EACH partial equation.
DHC7 can bound the terminal heat defect from above, and DST can pay
a specified shear-face integral of PD-eta P0. Those payments then
control the bounded DEFECT equations DHC9; they do not leave behind
a coercive term proportional to F0/h.

Along a fixed lag, exact GHC converts the current and heat differences
in DHC9 into the corresponding physical-current difference, again
with no extra copy of dissipation. Any improvement of the original
critical coefficient must therefore introduce another actual estimate
linking the large physical entropy to these bounded defects or to
a genuinely paid fine edge. The already proved defect bounds and
their chronological algebra alone supply no such link.
