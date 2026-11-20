# A conditional receiving ball at the remaining Stein variance

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **RVM34**.
Status: proved from the same local PHI input and existing SDR joint
limit; independent audit requested. This strengthens the compact
fraction-window statement SCM34 without changing its audited bytes.
The remaining condition is a normalized current-state core, not a
fraction-away-from-endpoints restriction.

## RVM1. Sources and statement

The exact preceding compact theorem is
`duality_compact_stein_conditional_minorization.md`, blob
**d245328c462a8f2b396b2445610cc613b568b642**, independently audited in
`audits/mollification_audit_compact_stein_minorization.md`, blob
**ba9cf1c1b3ff61d056318b6e0088eb79481215ff**.
Its only external input is the local parabolic Harnack theorem in
Lierl--Saloff-Coste, [arXiv:1210.4586v2](https://arxiv.org/pdf/1210.4586),
Theorem 5.2. All use of that result below stays inside normalized
Euclidean compact sets with uniformly comparable speed and energy.
The existing SDR construction is blob
**ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4**.

Let W_s=sqrt(theta s) Z_(log s) be the actual attached Stein bridge,
where theta is the original transported row variance. Fix B,R<infinity.
There exists c_(B,R)>0, depending only on B,R and the SDR structural
constants, such that for every 0<s<1, on

    |W_s|<=B sqrt(theta s),

one has the conditional measure inequality

    P(W_1 in dw | actual Stein past at s, incoming row,theta)
       >= c_(B,R) [theta(1-s)]^(-d/2)
             1_(|w-W_s|<=R sqrt(theta(1-s)))dw.         (RVM1)

It is understood on the one common parameter full-measure set of SDR
and with the usual augmentation of the bridge filtration. For source
integrals it suffices, and follows directly by Fubini, for ds-almost
every s. The same past-test argument also yields fixed deterministic
fractions simultaneously on a countable determining set and then by
right-continuity. The centre is W_s. A fixed ball centred at zero would
have an exponentially poor constant near s=1 and is not being used.

## RVM2. Smooth short-time kernel lower bound at its own scale

For a smooth SDR approximation, fix a normalized start z with |z|<=B.
Let h in (0,log 2]. For a proposed finite target multiplier R_0,
choose a fixed ball of radius A>B+2R_0+10. On that ball the speed
density p_n=f_n gamma and conductivity p_n tau_n are uniformly
comparable to Lebesgue density and identity. The uniform local PHI
from SCM1 is therefore available at every sufficiently small scale.

For each fixed R_0 there is c_(B,R0)>0 such that

    P_n^z(Z_h in dy)
        >=c_(B,R0) h^(-d/2)
                            1_(|y-z|<=R_0 sqrt(h))dy,
                         0<h<=log 2.                  (RVM2)

To see the short-time part explicitly, kill at the boundary of a fixed
larger compact ball. For a small fixed epsilon>0, the stopped bounded
bracket and bounded drift give

    E sup_(u<=epsilon h)|Z_u-z|^2
        <=C epsilon h+C_B epsilon^2 h^2.

Choose epsilon and a fixed radius multiple so that at least half the
mass at time epsilon h lies in B(z,c sqrt(h)), uniformly in h. The
killed kernel relative to p_n(y)dy is then at least c h^(-d/2) at some
point of that ball. A scaled interior Harnack chain from that point to
any (h,y) with |y-z|<=R_0 sqrt(h) has a number of cylinders bounded in
terms of R_0 and the structural constants. Its spatial radius is a
fixed multiple of sqrt(h), so all cylinders stay in the chosen compact
ball. This proves RVM2 for sufficiently small h. The remaining closed
time interval up to log 2 follows from SCM2, decreasing the constant.
Multiplication by the local lower bound for p_n converts the kernel to
Lebesgue density. All constants are independent of n and the row.

This derivation uses the same weighted PHI as SCM, not an arbitrary
uniformly elliptic nondivergence heat-kernel assertion. In particular
it does not presume a general Aronson theorem for every Borel
nondivergence diffusion.

## RVM3. Smooth long-time compact floor

The linear drift and bounded covariance give the exact Lyapunov bound

    E_n^z |Z_t|^2 <=exp(-t)|z|^2+dL(1-exp(-t)).         (RVM3)

Fix h0=(log 2)/2. Choose A large enough that, for all t>=0 and |z|<=B,
P_n^z(|Z_t|<=A)>=1/2. For h>=log 2 use the smooth Markov property at
h-h0 and the compact transition floor SCM2 for the last time h0.
For every fixed target radius B_1,

    P_n^z(Z_h in dy)>=c_(B,B1) 1_(|y|<=B_1)dy,
                  |z|<=B, h>=log 2.                  (RVM4)

The bound is uniform over the entire unbounded time interval. It does
not follow from repeating a compact killed lower bound for h time
units; such repetition would unnecessarily lose an exponential in h.
Here the original confining OU drift provides a fresh compact mass at
the beginning of the final fixed time interval.

## RVM4. Transform to the remaining variance

Set h=log(1/s), z=Z_(log s)=W_s/sqrt(theta s), y=Z_0=W_1/sqrt(theta).
The desired receiver ball in RVM1 is exactly

    |y-sqrt(s) z|<=R sqrt(1-s).                        (RVM5)

If s>=1/2, then h is comparable to 1-s and

    |sqrt(s)z-z|<=(1-sqrt(s))B<=C B h.

Thus RVM5 lies in |y-z|<=C(B+R)sqrt(h), and RVM2 yields a lower density
c_(B,R)(1-s)^(-d/2) on that ball. If s<=1/2, the RVM5 target is
contained in a fixed ball B_(B+R), while (1-s)^(-d/2) is uniformly
bounded above. RVM4 therefore gives the same lower bound after changing
the constant. Multiplication by theta^(-d/2) proves RVM1 at every smooth
stage. This explains why the centre W_s avoids any singular cost as
the remaining fraction tends to zero.

## RVM5. Preserve the full past in the same joint weak limit

The lower kernel just obtained depends continuously on the current
state after replacing its indicator ball by a continuous cutoff
supported in a slightly larger receiver ball and equal to one on the
desired smaller ball. For each fixed s and nonnegative continuous
endpoint test phi, the lower integral

    [theta(1-s)]^(-d/2)
       int phi(w) chi((w-W_s)/sqrt(theta(1-s)))dw

is a bounded continuous function of W_s for fixed theta. At the
normalized Z level theta does not appear. Multiply the smooth Markov
inequality by every nonnegative continuous past functional, retaining
f exactly as in SCM3. Pass through the ORIGINAL SDR joint weak limit.
Finite-measure domination extends the resulting inequality to all
Borel past tests, and a countable endpoint-test family yields the
conditional kernel bound. The enlargement/shrinkage of the fixed
receiver radius only changes c_(B,R), since RVM2--4 held for every
finite radius. A current-state cutoff equal to one on B_B and supported
in B_(B+1) handles the core boundary.

The countability, parameter disintegration, filtration augmentation,
and actual-atom coverage are exactly those detailed in SCM3. They
require no limiting Markov property. Original endpoint attachment
then transfers the inequality to the literal physical receiving mark.
The unrevealed independent future exogenous clock can be retained, but
revealing the endpoint itself before taking this conditional law is
not permitted. No original physical law is replaced.

## RVM6. A common receiving ball for two actual current histories

Let theta_i be comparable to the same original exogenous mark Q,
and put q=Q(1-s). At the two current histories define their actual
intermediate physical velocities

    V_i=v_pre,i+W_s^i.

Suppose both normalized current-state cores in RVM1 hold and

    |V_0-V_1|<=L_v sqrt(q),                            (RVM6)

for a fixed L_v. Take R in RVM1 sufficiently large in terms of
L_v,c_-,c_+. Then both lower receiving balls contain a common ball
B_rec of radius c sqrt(q), centred for example at (V_0+V_1)/2.
Each original conditional endpoint density dominates c q^(-d/2)
there. For any nonnegative native heights whose arithmetic bridges
are U_i(s)=E[H_i^end|their actual Stein past],

    U_0(s)+U_1(s)
       >=c q^(-d/2) int_(B_rec)
                    [H_0(t,x_0,v)+H_1(t,x_1,v)]dv.    (RVM7)

If the native same-velocity spatial pair barrier is at least G on
that actual receiving ball, then its volume cancels q^(-d/2), giving

    U_0(s)+U_1(s)>=c G.                                (RVM8)

This is uniform over ALL fractions 0<s<1 and all original Q>0. The
only geometric restrictions are the normalized current-state cores,
the current velocity matching RVM6, and validity of the original
height barrier on the actual receiving ball. At finite classical
stage that ball must be inside the verified native box, or its omitted
portion must be retained. No evaluation of a merely measurable
endpoint density at a posterior-selected single velocity is involved.

The velocities and the bridge conditional expectations can depend on
the entire past; no state-function representation for U is asserted.
Therefore RVM7--8 can be applied on a posterior pair of full latent
histories. This is exactly the appropriate setting for the current
arithmetic-height observation.

## RVM7. Remaining source and tail obligation

RVM8 supplies a current-channel receiving barrier, without a singular
fraction deletion. It does not bound the posterior mass where either
normalized current state is large or where |V_0-V_1| exceeds L_v sqrt(q).
Reverse endpoint concentration RSC34 and receiver-core dilution RCG34
can control parts of those sets with the true endpoint masses retained.
Any remaining mass still needs an actual-source-paid bound or a strict
history scale. In particular neither RVM1 nor RVM8 licences replacing
a tested source reserve by an unweighted birth budget.
