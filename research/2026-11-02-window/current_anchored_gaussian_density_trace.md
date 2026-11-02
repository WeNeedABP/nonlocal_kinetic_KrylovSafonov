# Anchored Gaussian tubes converge in density and trace the full posterior

Date: 2026-11-02. Author: /root/signed_current.
Status: candidate theorem with full localization proof; independent
audit requested. Work on the actual extreme replacement law of EAF.
The conclusion concerns the REGULAR anchored pressure component. No
small-gap signed-current bound or singular-pressure trace is claimed.

## AGT1. Why a stronger convergence statement needs a proof

ECI identifies a continuous anchored clock as a(t,Z_t)dt. Absolute
continuity of a limiting clock alone does NOT imply L1 convergence
of arbitrary approximating densities. The proof here uses the exact
Gaussian crossing tube, a fixed nonzero gap, bounded crossing velocities,
and WCP's uniform integrability to establish that convergence.

Fix an interior compact time strip, and let (X,V),(X',V') be independent
actual paths. Put D=X-X' and W=V-V'. At a transverse meeting tau,
neither velocity jumps, and D'(tau)=W_tau. The latter assertion uses
continuity of W at tau and the kinetic relation D'=W, not differentiability
of an arbitrary cadlag function at an arbitrary time.

Choose a bounded nonnegative ROOT weight rho_tau<=1 which retains:

- the regular pressure carrier and the FIRST anchored velocity;
- a compact crossing-velocity cutoff |V_tau|,|V'_tau|<=M;
- a velocity-gap cutoff |W_tau|>=delta>0;
- the fixed interior time strip.

Smooth cutoffs can be used for the last velocity restrictions. The
ordinary graph/regular-carrier test is made at the ACTUAL ROOT, not
at a nearby Gaussian-tube time. Testing graph membership at tube times
would incorrectly select both orientations, because the ordinary graph
holds dt-almost everywhere along both paths.

The partner-averaged weighted clock

 A_rho(dt)=E'[sum_tau rho_tau |W_tau| delta_tau(dt)]

is intrinsic, continuous, L2 and dominated by the anchored clock.
Its expected phase measure is absolutely continuous with respect to
ordinary phase occupation. ECI therefore gives

                    A_rho(dt)=a_rho(t,Z_t)dt.       (AGT1)

Current-state pair weights are allowed here: after partner averaging,
the clock still depends only on the first phase segment. Its mean is
dominated by the anchored mean. No Markov claim about a tilted partner
law is used.

## AGT2. A legitimate latent decomposition of the Gaussian tube

For almost every pair of paths, there are only finitely many meetings
on the compact strip with |W_tau|>=delta/2. Otherwise an accumulation
time and the left/right limits of W force the crossing speeds along
that accumulating side to tend to zero. Meeting at a velocity jump is
excluded by WCP. Choose disjoint open neighborhoods I_tau of these
roots such that D is strictly monotone there, W has its root sign and
|W|>=delta/4. At a retained root also shrink I_tau so the velocities
remain bounded by M+1. A measurable rational-interval choice suffices.

Let g_epsilon denote the centered Gaussian density of variance
epsilon^2. Define the nonnegative selected pair tube density

 Q_e(t;omega,omega')
   =sum_tau rho_tau 1_(t in I_tau)
                  W_t^2 g_(sqrt(2)epsilon)(D_t).    (AGT2)

It is bounded by the full positive W2 tube. Its selection is a
post hoc LATENT decomposition by actual roots. It is not asserted
to be adapted or to equal the original tube multiplied by a Borel
graph indicator at time t. This decomposition is used only to analyze
the original positive observation measure.

For each retained root, kinetic continuity and the change of variable
t=tau+epsilon s give

 integral |1_(I_tau) W_t^2 g_(sqrt(2)epsilon)(D_t)
       -W_tau^2 g_(sqrt(2)epsilon)(W_tau(t-tau))|dt ->0. (AGT3)

To check domination after this rescaling, use
|D_t|>=delta |t-tau|/4 on I_tau and bounded W there. The resulting
Gaussian in s is integrable. The complement outside I_tau has vanishing
mass for the linearized Gaussian. Summing finitely many roots proves
the pairwise L1 linearization.

WCP's Gaussian tube estimates give uniform integrability of the full
pair tube masses; the linearized masses are bounded by the finite-L2
weighted meeting clock. Thus the pairwise L1 error tends to zero also
in expectation. Conditional partner averaging and Jensen give

 E integral |q_e(t,omega)-l_e(t,omega)|dt ->0,        (AGT4)

where q_e=E'[Q_e] and l_e is the partner average of the linearized
sum. The fixed buffered endpoints have no lost face: the roots lie
inside the larger time interval, and the Gaussian tails outside that
interval vanish. No source age or initial layer is changed here.

## AGT3. Marked approximate identities of an AC clock converge in L1

For each first path retain the crossing slope as a mark:

 nu_omega(dt,dw)=E'[sum_tau rho_tau |W_tau|
                                      delta_(tau,W_tau)(dt,dw)].

Its time marginal is a_rho(t,Z_t)dt by AGT1, and its slope mark lies
in delta<=|w|<=2M. The linearized density has the exact expression

 l_e(t,omega)=integral K_(epsilon,w)(t-s)nu_omega(ds,dw),
 K_(epsilon,w)(r)=|w| g_(sqrt(2)epsilon)(wr).        (AGT5)

Each K is a probability density. Its L1 distance from K_(epsilon,w0)
is at most C_delta |w-w0|, uniformly in epsilon on this bounded mark
set. This follows by differentiating the scaled Gaussian in |w| and
integrating the absolute derivative, which is O(1/|w|).

Partition the compact slope set into finitely many intervals of width
eta. The restriction of nu_omega to each interval has an L1 time
density a_j, since it is dominated by its AC time marginal. Replacing
w by one representative gives a sum of ordinary Gaussian convolutions
K_(epsilon,w_j)*a_j. This tends in L1 to sum a_j=a_rho. The replacement
error is at most C_delta eta A_rho(T). Let epsilon go to zero and then
eta go to zero. The whole L1 difference is bounded by 2 A_rho(T), so
the same convergence holds in expectation over the first path.

Together with AGT4 this proves the substantive density conclusion

              q_e -> a_rho(t,Z_t) in L1(dt dP).    (AGT6)

In particular these selected anchored tube densities are uniformly
integrable with respect to dt dP. This statement has not been inferred
from cumulative clock convergence alone.

## AGT4. Ordinary recovery of a bounded posterior mean

Let T_t be a jointly measurable bounded actual history label, |T_t|<=L,
and put

 a(t,x)=E[T_t | X_t=x],
 a_e(t,y)=E[T_t g_epsilon(y-X_t)]/rho_e(t,y).       (AGT7)

The full ordinary posterior is used, without restricting its population
to the selected roots or to an anchored subpopulation. If N is one
independent standard Gaussian, then

 a_e(t,X_t+epsilon N)-a(t,X_t) ->0
                  in L1(dt dP dgamma(N)).         (AGT8)

Indeed a_e is the conditional expectation of a(t,X_t) under the
independent noisy observation. Approximate the bounded Borel a in
ordinary occupation L1 by bounded continuous time--space functions.
Conditional expectation contracts L1, and the continuous approximants
are recovered because epsilon N tends to zero. This proof needs no
continuity of a or of the history tag.

## AGT5. The shared Gaussian observation is paid exactly

The original two-copy physical-observation pressure before the chart
change is

 (1/2) E[ W_t^2 g_epsilon(y-X_t)g_epsilon(y-X'_t)]dy dt.

Integrating in y gives (1/2)E[W_t^2 g_(sqrt(2)epsilon)(D_t)]dt.
Conditionally on the two paths and t, its observation point has law

          y=(X_t+X'_t)/2+(epsilon/sqrt(2))N.        (AGT9)

Set z=D_t/epsilon and n=(y-X_t)/epsilon. The density of n relative
to the standard Gaussian density is

 sqrt(2) exp[-(n+z/2)^2+n^2/2]
                         <=sqrt(2) exp(z^2/4).     (AGT10)

Thus on |D_t|<=R epsilon, the joint selected-tube density in
(t,omega,n), relative to dt dP dgamma(n), is bounded by C_R q_e(t,omega).
AGT6 gives uniform integrability of this joint density. The ordinary
posterior recovery AGT8 therefore implies

 integral_(selected tube, |D|<=R epsilon)
           |a_e(t,y)-a(t,X_t)| ->0.               (AGT11)

The complement |D|>R epsilon cannot be ignored without a payment.
The same root rescaling as in AGT3 shows that its limiting total mass
is bounded by A_rho(T) times the centered Gaussian tail beyond R,
with the appropriate variance-two convention. Uniform integrability
of the tube masses permits this statement in expectation. Since the
posterior values are bounded, let R increase to remove this tail.
This proves AGT11 without the restriction on D.

## AGT6. Freeze the ordinary mean at its true anchored root

For almost every first path, the bounded measurable function
t->a(t,X_t) has Lebesgue points at almost every time. AGT1 makes the
selected root clock absolutely continuous in time, so it gives no
mass to the exceptional times. For delta<=|w|<=2M, the kernels in
AGT5 are bounded by one fixed rescaled integrable Gaussian envelope.
At each such Lebesgue point,

 integral K_(epsilon,w)(t-tau)
               |a(t,X_t)-a(tau,X_tau)|dt ->0

uniformly over the bounded slope mark. Dominated convergence under
the finite clock, followed by AGT3--4, transfers the result back to
the actual selected tubes. Combining it with AGT11 proves

 integral_(selected latent tube)
               |a_e(t,y)-a(tau,X_tau)| ->0.        (AGT12)

Here tau is the true root assigning that piece of tube. This is a
strong trace statement for the FULL posterior mean, even though the
positive tube decomposition itself retains only the anchored component.
The unselected pressure has not been declared zero.

For the posterior velocity mean u_e, first apply the argument to
bounded truncations of V. The ordinary graph gives their ordinary
means as the same truncations of u. The elementary two-copy bound
sigma_e E[|V-V_L| | observation]<=2 sigma_(|V-V_L|), together with
PWM's velocity-tail payment, removes the truncation. Equivalently CTI8
gives tightness of the posterior mean mark and PWM pays its first
moment tails. Hence the mean mark c_e in CTI has trace

                         c=u                     (AGT13)

on this regular anchored component. Fixed-h uncapped source labels
can likewise be recovered by positive truncation and HLS's actual
count-pressure tail bound. No truncated-label source equation is used.

## AGT7. Both orientations and the regular pressure limit

Every regular transverse pair has exactly one anchored endpoint.
Repeat the construction with the second endpoint anchored. The two
root-selected pieces, with the original symmetric factor one half,
exhaust the regular pressure as delta decreases and M increases.
WCP pays the low-gap PRESSURE mass, and PWM pays velocity tails.
This exhaustion only identifies posterior marks; it does not divide
the low-gap mass by |W|.

The unselected roots on the singular-pressure carrier remain present.
Their observed base locations approach their actual root locations,
so their limiting base measure is the original Pi_s, even when that
Borel carrier is not closed. At a regular root PPA11 gives a unique
completed inverse-chart fiber; the observed chart location approaches
that fiber. Thus the preceding trace identifies the regular part of
every joint marked PPA/CTI observation limit.

In particular, for bounded actual tags satisfying CTI/HLS's no-tag-jump
at-meeting hypothesis, the regular marked limit obeys

 c=u,       a_e-mark=a=E[T|ordinary base],
 I_T(c)=T_anchor,
 weaklim(sigma_e a_e)=sigma a on the regular component. (AGT14)

The final identity also follows from AGT12 directly, or from CTI10
and EAF's ordinary anchored-tag mean. Therefore the two FINITE regular
debts in CTI13 vanish separately: its posterior-mean defect is zero,
and its combined center-shift term (u-c)s_T is zero on the actual
nonzero-gap pair law. This is consistent with TTC: averaged-tag
pressure sigma_T still involves the OTHER endpoint and need not equal
a sigma.

## AGT8. What is still not proved

This proof removes the regular observation-center and posterior-mean
ambiguities on the selected extreme law. It does not prove convergence
or integrability of the uncentered s_T=(T-T')/(V-V'), nor estimate
integral j_T partial_r log(1+a). The fixed-gap density proof supplies
no quantitative estimate uniform as delta decreases. Singular pressure
does not have the AC anchored clock used in AGT1. These remain separate
obligations in the current closure.

Dependencies: EAF/EOS/ECI for AGT1; WCP/PWM for actual Gaussian tubes,
no meeting jumps and uniform integrability; PPA for the regular anchor
and common-chart projection; CTI/SCP for posterior algebra; HLS for
uncapped actual source-label tails. All phase/source/partner objects
come from the same selected replacement law.
