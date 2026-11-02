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

## DHC7. Full future Gram comparison at arbitrary fine spatial resolution

The natural Student scale restriction in DHC7 is unnecessary if the
ACTUAL recent cap is retained. Here is a separate Gaussian proof;
it does not assert the false cap-free Gaussian analogue of DHC4.

Let m,n,d be common Gaussian observations with positive covariance
Sigma of latent measures satisfying n<=K m and 0<=d<=delta m,
0<=delta<=1. Additional common convolution, including the original
fixed rational velocity observation, is permitted. Write M=mass(m),
A=e^T Sigma^(-1)e, r=n/m, c=d/m. Gaussian score Jensen gives

    J_e(m,n)<=4 K M A,
    int m |partial_e c|^2<=4 delta^2 M A.          (DHC10)

For the second estimate, expand partial c=(partial d-c partial m)/m
and use d<=delta m, mass(d)<=delta M, and the ordinary Gaussian
Fisher bounds for d and m. These are integral score bounds; no
pointwise Gaussian score bound is asserted.

Set a=partial_e log r and b=partial_e log(1+c), interpreting the
integrals by positive approximation at zero n. Then

    J_e(m+d,n)=int n [r/(1+c+r)](a-b)^2.

The change from r/(1+r) to r/(1+c+r) costs at most delta J_e(m,n).
Moreover int n b^2<=K int m (partial c)^2<=4 delta^2 K M A.
Cauchy--Schwarz bounds the cross term, and therefore

    |J_e(m+d,n)-J_e(m,n)|<=C delta K M A.          (DHC11)

The same argument applies throughout an additional Gaussian heat
step; its covariance only increases. The old-entropy defect remains
between -N log(1+delta) and zero. Thus

    |L_q^e(m+d,n)-L_q^e(m,n)|
                    <=C delta K M min(q A,1).     (DHC12)

Likewise, if b<=a_* m with fixed a_*, Gaussian score Jensen and
the bounded-ratio entropy cap give

    L_q^e(m,b)<=C_(a_*) M min(q A,1).              (DHC13)

Apply fixed-old convexity DHC2 to the ACTUAL decomposition in DHC4,
then DHC12 to its old denominator. Conditioning first on the actual
clock and then on the independent auxiliary covariance gives

    L_q^e(mD,nD)<=eta L_q^e(m0,n0)
             +C M[(1-eta)+delta K]min(q A,1).      (DHC14)

Here K=1/h is the actual latent recent cap. Priors do not change when
the inserted AUXILIARY q atom is added. Take Sigma to be the entire
independent future directional Gram on an interval of length ell,
with any additional positive spatial blur. DGI2 proves, for both
e=(0,theta) and e=(-ell theta,theta),

    E (tau e^T Sigma^(-1)e)^alpha<=C/ell.

Stable q integration of DHC14, followed by averaging the auxiliary
clock, therefore yields

    L_tilt^D<=eta L_tilt^physical
       +C M[(1-eta)+delta/h]/ell.                 (DHC15)

The same holds for the vertical loss. The normalization tau is
included in the inserted heat and cancels in the inverse-Gram bound.
The auxiliary clock is independent of the actual priors, so its
inverse-moment expectation separates from M; this is not inferred
for a clock that controls those priors. With delta<=C ell and
1-eta<=ell/h, the error in DHC15 is C M/h. Averaging physical time
costs at most C M_* T/h under the existing old-mass bound.

This version is uniform in arbitrarily fine additional spatial blur,
at a fixed upper-q cutoff and every sigma in (0,2). It uses the full
infinite small-q auxiliary Gram; finite empty-clock bands alone do
not supply its inverse bound. The existing positive-blur limit or
a temporary Gaussian regularization may be used to pass to that
Gram. It changes neither the exact cancellation DHC9 nor the remaining
physical-current obligation.

## DHC8. A sharper entropy-paid Gaussian old-addition bound

There is also a cap-free replacement for DHC11, with entropy on its
right side. Assume F=H_psi(m,n)<infinity and M,N>0. Put

    D=KL((n/N) dz || (m/M) dz).

Lift the probability n/N through the OLD Gaussian posterior. Its
relative entropy against the original old-prior-times-Gaussian law
is exactly D. The Gaussian exponential moment of any normalized
one-dimensional noise projection and the entropy variational bound
give its second moment at most 4D+2 log 2. Consequently

    int n |partial_e log m|^2<=C N(D+1) A,
    int n |partial_e log n|^2<=N A,
    int n |partial_e c|^2<=C delta^2 N(D+1) A.

For the last line, partial c is the old-posterior covariance of the
bounded latent label d/m in [0,delta] with the Gaussian score. The
same coefficient/cross/square calculation as DHC11 now proves

    |J_e(m+d,n)-J_e(m,n)|<=C delta N(D+1) A
                           <=C delta(F+M+N) A.   (DHC16)

The second inequality uses

    N D=int n log(n/m)-N log(N/M)
        <=F+N+M/euler.

During a common heat step F decreases, so the analogous heat bound
is C delta(F+M+N)min(q A,1). Its stable q integral costs
C delta(F+M+N) A^alpha. For a random auxiliary Gram this expression
must still be averaged JOINTLY: F depends on that Gram. Replacing F
by the entropy before the independent Gaussian observation is a
valid upper bound and restores independence, but that finer-prior
entropy need not already have a uniform bound. DHC15 is the complete
uniform actual fallback; DHC16 records precisely the weaker-than-cap
information cost when such a finer entropy is separately available.

## DHC9. The actual old/recent joint cap

For the original A-count flag W and accepted discounted weight Z_h,
the pathwise sum of accepted birth weights is at most 1-W. Hence

    h Z_h<=1-W,   G=2-W.

The actual old Doob addition is d=c_ell W rho, where
c_ell=1-exp(-lambda_A ell/2). Dividing the pathwise inequality
W+2h Z_h<=2-W by G, then applying the common observation, proves

    d/(c_ell m)<=1-2h r,   r=n/m,                 (DHC17)

when c_ell>0. At c_ell=0 the addition is zero. This is an INEQUALITY,
not a functional relation between the observed ratios. In particular
r<=1/(2h), but r[d/(c_ell m)] can still have order 1/h. DHC17 alone
therefore does not improve the h power in the old Gaussian payment.

## DHC10. Dependence and finite-band audit of the full-Gram payment

The hypothesis is RDC's two-clock model: actual physical/current
priors are conditional measures given the actual future B time/q
clock C, while the entire auxiliary Poisson clock Ctilde is independent
of the actual path, A seeds and C. The latent measure inequalities
in DHC4 hold fiberwise in C by RSG's preserved A compensator. Neither
the accepted source nor either latent prior reads Ctilde. Thus M,N,
delta and the latent caps in DHC14 can be fixed before averaging
Sigma(Ctilde). Conditional priors may depend arbitrarily on C;
no independence from the ACTUAL clock is required.

The relevant master cutoff Q>0 is fixed. Its auxiliary q intensity
has the uniform stable lower bound on (0,q0] for some fixed q0<=Q,
and a stable upper bound on (0,Q]. These are exactly the DGI
hypotheses. They also hold for bounded-increment selected channels
when their small-q truncated Gaussian acceptance probability stays
bounded below. No exact Gaussian physical endpoint law is needed.

For a fully explicit limiting construction, first keep a positive
spatial base blur and a temporary positive Gaussian velocity blur.
Let Sigma_n increase through finite q-band covariances to Sigma.
At fixed temporary blurs all inverses are finite, and

    e^T(Sigma_n+Sigma_base)^(-1)e
        decreases to e^T(Sigma+Sigma_base)^(-1)e.

The initial positive base supplies an integrable deterministic upper
bound. Hence the expectations of their alpha powers converge, and
the limit is at most C/ell by DGI. One must take this auxiliary
band limit BEFORE discarding the temporary Gaussian blur; an empty
finite clock has no uniform inverse bound by itself.

At each fixed extra q, Gaussian kernels converge in L1 after the
positive base convolution. The common ratios stay in a fixed finite
cap (h is fixed during this limit), on which the homogeneous entropy
integrand has bounded first derivatives. Thus both entropies and
their q heat losses converge. First integrate q away from zero,
then use DHC12--14 and the inverse-moment bound for the small-q tail.
Equivalently apply DHC12--14 directly to the almost surely positive
full Gram; its stable q integral is absolutely integrable. These
give the same full-Gram inequality.

An actual-clock finite-band exhaustion is separate: its conditional
expectations converge in L1 after common positive observation, by
the product conditional-expectation argument of PBC. The caps and
mass constants persist under each coarsening. Auxiliary independence
persists, so the preceding uniform estimate survives that exhaustion.

Finally, at fixed ell>0 the full Sigma is almost surely positive.
The temporary Gaussian blurs can be removed using L1 kernel
convergence, entropy continuity on the cap, and the bound
e^T(Sigma+Sigma_base)^(-1)e<=e^T Sigma^(-1)e. The original rational
velocity observation remains fixed. Therefore DHC15 really is
uniform down to arbitrarily fine extra spatial blur, including zero
extra blur at each fixed positive ell. This does not assert any
zero-lag convergence of the chronological current, nor interchange
the shrinking lag with an unregularized finite-clock inverse.

## DHC11. Two-sided heat comparison at the same fine observation

The attenuation part also has an absolute heat payment. Directly,

 J_e(m,eta n)-eta J_e(m,n)
   =-eta(1-eta) int m (partial_e r)^2
                                  /[(1+eta r)(1+r)].

Since eta(1+r)/(1+eta r)<=1, its absolute value is at most
(1-eta) J_rev, where

    J_rev=int m [partial_e log(m/(m+n))]^2
          <=4(M+N) A.                            (DHC18)

The last inequality follows from ordinary Gaussian Fisher Jensen
and m<=m+n; it needs no cap on n/m. The attenuation entropy defect
lies between eta N log eta and zero, whose width is at most
(1-eta)N. Consequently its before/after heat difference satisfies

 |L_q(m,eta n)-eta L_q(m,n)|
              <=C(1-eta)(M+N)min(q A,1).         (DHC19)

For a positive recent addition b<=k m, 0<=k<=k0 fixed, set c=b/m.
In J_e(m,n+b), the coefficient change from 1/(1+r) to 1/(1+r+c)
has absolute size at most k J_rev. Also
int m(partial c)^2<=4k^2 M A. Cauchy--Schwarz against J_rev bounds
the cross term by C k(M+N)A, and the square term by C_(k0)k M A.
The entropy addition defect lies in

    0<=H(m,n+b)-H(m,n)<=k N+M psi(k),

by DST1. Thus, including the large-q cap,

 |L_q(m,n+b)-L_q(m,n)|
                    <=C_(k0) k(M+N)min(q A,1).   (DHC20)

Apply DHC19 to the physical pair, DHC20 to its eta attenuation and
actual beta addition (k=K_ell<=C(1-eta)), and DHC12 to the final old
addition. In that last step the numerator cap is
K'=eta/h+K_ell<=C/h for small h. This gives the pointwise estimate

 |L_q(mD,nD)-eta L_q(m0,n0)|
   <=C{[(1-eta)+K_ell](M+N)
                              +delta K' M}min(q A,1).       (DHC21)

All three steps use the SAME original prior and the SAME independent
auxiliary Gaussian observation; no actual Palm prior is frozen or
changed. DHC10 justifies the full-Gram average. Stable q and angle
integration, then physical-time averaging, yield

    |L_tilt^D-eta L_tilt^physical|<=C_T,R/h,
    |L_v^D-eta L_v^physical|<=C_T,R/h,             (DHC22)

where the absolute values may also be placed inside the physical-time
integral. We used int M_s ds<=M_*T, int N_s ds<=L,
delta<=C ell and (1-eta)+K_ell<=C min(ell/h,1). These are actual
source/mass bounds, not an assumed entropy bound. The comparison is
uniform in extra spatial blur, at fixed master cutoff and every
stable order in (0,2). It strengthens DHC15 to an absolute response
payment. The leading coefficient on the physical loss is still eta,
and the exact chronological cancellation DHC9 remains in force.

## DHC12. The actual old response alone has only a logarithmic h cost

The entropy-paid estimate DHC16 has a useful immediate actual bound.
If n<=K m then

    H_psi(m,n)<=N log(1+K),

because psi(r)<=r log(1+r). This holds after every common observation,
so its right side is independent of the resampled Gaussian Gram.
In DHC16 and its heat version one may therefore replace F+M+N by
M+N[1+log(1+K)] before averaging that Gram. Stable q integration gives

 E int |L_q(m+d,n)-L_q(m,n)| nu(dq)
       <=C(delta/ell){M+N[1+log(1+K)]}.            (DHC23)

For the actual final numerator K=eta/h+K_ell<=C/h and delta<=C ell,
the old-denominator part of the total heat comparison is only
O(M+N log(1/h)), or O(M_*T+L log(1/h)) after time averaging (with
the bounded future mass included). This is stronger than its C/h
fallback. It still uses the actual cap through its entropy bound;
it is not the false cap-free mass-only Gaussian perturbation estimate.
The attenuation and bounded future-birth parts of DHC22 retain their
C/h costs, and no critical-coefficient improvement follows.
