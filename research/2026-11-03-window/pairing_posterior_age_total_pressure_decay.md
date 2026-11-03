# Posterior-age entropy has small total pressure on a buffered short slab

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new auxiliary theorem; independent audit requested.
This controls a NONLINEAR posterior-age population's total monotone pressure
by domination with actual finite source-cohort laws. It does not pay the
antisymmetric tagged current in the original population's chart.

## APT1. Exact ordinary-time population and scope

Let P be one actual scalar kinetic law on [0,T_0], with X'=V and a predictable
increment-even full stable row, 0<sigma<2, with the original structural bounds.
Assume the usual bounded initial phase, or the same uniform initial velocity
moment/maximal-tail premise used by PAP. The original law has a genuine fixed
finite source channel of rate lambda>0 and bounded even mark law Gamma; it
is a constant-rate thinning of the original row. Its actual count N is Poisson
with rate lambda relative to the original filtration. All selected marks
below are actual events of this source. No source-Palm kernel is evaluated
off its actual support.

Use the standard ZERO initial age and ordinary conditional posterior:

    c=1/h,  T_h(t)=c sum_(tau<=t, source) exp[-c(t-tau)],
    a_h(t,z)=E_P[T_h(t)|Z_t=z],  Z=(X,V),
    psi_age(a)=(1+a)log(1+a)-a,
    L_c=1+log(1+lambda+c),
    nu_h(t,dz)=[1+psi_age(a_h(t,z))]mu_t(dz)/L_c.       (APT1)

This is the ordinary dt phase population. It is NOT a claim about its
exceptional receiving source trace gamma_h or g_h^src from FAT. In particular
no posterior mean at an actual source is replaced by a+c.

Fix an original positive age t_*>0 and a buffered slab

    I=[s,b],  b-s=ell h,  s>=t_*,  b<=T_0,

with ell fixed. PTC5 supplies the original fixed-time concentration

    sup_x P(|X_t-x|<=r)<=C_* r^beta,
                    t in [t_*/2,T_0], 0<r<=1,        (APT2)

for one structural beta in (0,1). Constants below can depend on the fixed
source, T_0, t_* and ell. We use a fixed p in (0,min(1,sigma)); p=sigma/2
is an admissible structural choice. No density bound is assumed.

For psi(v)=arctan(v), set

    C(v,w)=(v-w)(psi(v)-psi(w))>=0.

The theorem is the following short-slab pressure estimate, for compact
spatial observation g_e=phi_e*check(phi_e):

    limsup_(e->0) int_I int g_e(x-x')C(v,w)
                           nu_h(t,dz)nu_h(t,dz')dt
       <=C [h log(1/h)]^gamma_p,
    gamma_p=beta p/(beta+p)>0.                        (APT3)

The same bound holds for any nonnegative observation kernel with support
radius tending to zero and integral one. The usual fixed-space, then common
time-observation diagonal is valid. The proof retains full stable tails.

## APT2. A simple quadratic majorant avoids unbounded count powers

For c>=1 and z>=0,

    log(1+z)<=log(1+c)+z/c.

Since psi_age(z)<=z log(1+z), conditional Jensen for the square gives

    [1+psi_age(a_h)]/L_c
       <=1+a_h+a_h^2/c
       <=E[1+T_h(t)+T_h(t)^2/c | Z_t].             (APT4)

Let n=N((s,b]) and A=T_h(s). For EVERY t in I, pathwise,

    T_h(t)<=A+c n.

Therefore the fixed terminal path weight

    W=1+A+A^2/c+2c n+2A n+c(n)_2,
    (n)_2=n(n-1),                                    (APT5)

dominates 1+T_h(t)+T_h(t)^2/c simultaneously for all t in the slab.
Consequently the genuine terminally weighted path population

    nu_W(t,dz)=E_P[W delta_(Z_t)(dz)]

satisfies

    nu_h(t)<=nu_W(t)                                 (APT6)

at ordinary times. Its total mass M=E W is constant and uniformly bounded
in h. This domination uses only ordinary conditional expectations and a
positive path weight; it does not posit a new state-only Markov row.

## APT3. Main one-source components and an O(h) remainder

The exact pathwise decomposition of the initial quadratic term is

    A^2/c=D_s+R_s,
    D_s=c sum_(tau<=s) exp[-2c(s-tau)],
    R_s=2c sum_(tau<tau'<=s)
                            exp[-c(2s-tau-tau')].       (APT7)

Both are nonnegative. If m_s=E A=lambda(1-exp(-cs)), the actual Poisson
moment formulas give

    E D_s=(lambda/2)(1-exp(-2cs)),
    E R_s=h m_s^2,
    E[2A n]=2m_s lambda ell h,
    E[c(n)_2]=lambda^2 ell^2 h.                       (APT8)

Decompose the terminal weight into

    W_main=1+A+D_s+2c n,
    W_rem=R_s+2A n+c(n)_2.

Then

    E W_main<=C,  E W_rem<=C h.                       (APT9)

Each summand defines an ACTUAL finite path measure. The first three main
summands are initial-history weights at s and have the original future
after s. The fourth main summand selects one distinguished actual source
in I, counted with its original physical mark and its original postsource
future. The remainder summands select respectively zero, one, and two
distinguished future sources. Their possibly complicated initial histories
are retained. Thus every component has at most TWO distinguished sources
after s, independent of h.

The phrase "at most two" concerns distinguished sources only; all ordinary
source events and all other original physical jumps remain in the row.

## APT4. Actual factorial-cohort law and its uniform pressure potential

Here is the conditional law assertion used in APT3. Give a nonnegative
F_s-measurable weight F to original paths and distinguish m ordered actual
source events in (s,b], with joint mass

    F P(domega) sum_(s<tau_1<...<tau_m<=b) 1,
                    m=0,1,2.                       (APT10)

Normalization is made only when its total mass is positive. Reveal the
distinguished-event flag as these chosen events occur. If k events remain
at time t, the unnormalized conditional future count weight is

    [lambda(b-t)]^k/k!.

This follows from the ORIGINAL deterministic-rate Poisson compensator and
holds given the whole original F_t, not just the phase. At an unmarked
physical jump this future count weight is unchanged. Hence the unmarked
physical row is the original K. There is additionally a distinguished
source with rate k/(b-t) and the original mark law Gamma. At that event k
decreases by one. After the last event the future is exactly the original
P future from the actual postmark state. The divergence of the displayed
hazard near b does not create more than m actual distinguished events.

These assertions can equivalently be verified by the original marked
compensator on the joint measure APT10: the selected next mark contributes
the ratio of the remaining factorial weights, and the ordinary marks keep
their original compensator. This is the finite-count version of LMT18--20.
It is an actual augmented law absolutely continuous with respect to P on
the finite history, not an assumed off-support forced-jump construction.

For two independent such component laws, let D=X-X', W_v=V-V', and
Z_psi=psi(V)-psi(V'). For any nonnegative probability density g, the bounded
test F_g(D)Z_psi, F_g'=g and 0<=F_g<=1, has nonnegative streaming term

    g(D)C(V,V')dt.

The residual original-row drift of psi is bounded, and each distinguished
jump changes psi by at most pi. There are at most four such events for the
pair. The two bounded endpoint terms, bounded drift, and these actual
increments give, after EVERY stopping time S in the augmented pair law,

    E[int_S^b g(D_t)C(V_t,V'_t)dt | F_S]<=C.          (APT11)

The constant is uniform in initial phase, h, the number of already revealed
events, and the diverging distinguished hazard. This is the BCI15 proof
with a finite event count of four instead of two. The usual localization
and positivity/Fatou argument avoids any global first velocity moment.

Thus every main/remainder component pair has a uniform TOTAL positive
pressure bound, independent of its normalized initial law. Multiplying by
their true finite masses, APT9 immediately pays every pair involving at
least one remainder component by C h. No tail or concentration hypothesis
on the rare remainder's initial law is needed for this conclusion.

## APT5. Positive-age concentration of the main past-source left laws

The only new main initial measures are

    Lambda_q,s(dz)=E[c sum_(tau<=s)exp(-q c(s-tau))
                                         delta_(Z_s)(dz)],
    q=1,2.                                          (APT12)

Their masses are lambda(1-exp(-qcs))/q, hence bounded above and bounded away
from zero for small h and s>=t_*. Their normalized laws are genuine
initial-history tilts. Let M_s=sup_(0<=t<=s)|V_t|.

The full upper-row maximal bound, at any actual source stop tau, gives

    E[M_s^p | F_tau]<=C_p[1+sup_(t<=tau)|V_t|^p].

The actual source mark is bounded. After conditioning at each actual
source, compensate the predictable pre-source maximum. The exponential
age kernel has integral at most 1/q. The original maximal p moment is
uniformly bounded for p<sigma. Therefore

    int M_s^p dLambda_q,s(path)<=C_p.                (APT13)

This is LMT13's actual-source chronology argument, now using a full-tail
moment strictly below sigma. It does not use Holder with E T_h^2 and lose
a power of h. In particular the Lambda_q,s mass of {M_s>R} is <=C R^-p.

Put H=log(1/h), u_0=h H, and take h small enough that u_0<t_*/2. Births
older than u_0 have total Lambda_q,s mass at most C exp(-qH). For recent
births tau in [s-u_0,s], on {M_s<=R},

    |X_s-X_tau|<=R u_0.

Thus X_s in B(x,r) implies the PRE-SOURCE position X_tau=X_tau- lies in
B(x,r+R u_0). That event is predictable because X is continuous. Original
source compensation, followed by the ORIGINAL fixed-time bound APT2 at
tau>=t_*/2, gives

    Lambda_q,s(B_x(r))
       <=C[(r+R h H)^beta+R^-p+exp(-qH)].            (APT14)

There is no future endpoint event inside a compensator: it was removed by
the deterministic displacement inclusion and the separately paid maximal
tail. This is an h-dependent concentration modulus at precisely the
spatial scale needed for a short slab. It is not an endpoint density bound.

The original initial law mu_s, and the future one-source component whose
left law is exactly mu_s, satisfy the stronger APT2. Hence all normalized
MAIN component left laws satisfy APT14, uniformly over their finite list.

Their velocity maxima on the new slab also satisfy

    Q_main(sup_(s<=t<=b)|V_t|>R)<=C R^-p.             (APT15)

For initial age components this follows from APT13 and the conditional
upper-row maximal bound; the future-source component adds only its one
bounded distinguished mark. Removing that mark leaves the original
predictable residual row. No moment at or above sigma is claimed.

## APT6. First-exit pressure localization and conclusion

Take independent main components and let S_R be the first time either
velocity exceeds R, including s if already outside. Before S_R, an encounter
with supp g_e implies the LEFT-MEASURABLE event

    |D_s|<=2R ell h+C e.                             (APT16)

Condition first on both complete left histories, including any past-source
tilt. APT11 is uniform under that conditioning, so it can be multiplied by
this left event. Independence and APT14 bound the pressure before S_R by

    C[(R h(H+ell)+C e)^beta+R^-p+h].

After S_R, apply APT11 at the ACTUAL post-exit state, retaining all remaining
distinguished events, then use APT15. The tail costs C R^-p. Therefore

    E int_s^b g_e(D_t)C(V_t,V'_t)dt
       <=C[(R h(H+ell)+C e)^beta+R^-p+h].             (APT17)

Let e tend to zero first. Choosing

    R=[h log(1/h)]^(-beta/(beta+p))

above the fixed source/initial scale gives C[h log(1/h)]^gamma_p. Sum the
finite main-component pairs with their bounded masses and add the C h
remainder estimate from APT4. This proves the same bound for nu_W. Positive
measure domination APT6 and the nonnegative pair kernel then prove APT3 for
the actual nonlinear posterior-entropy population nu_h.

At fixed h, positive domination by the finite cohort mixture also pays the
local first-velocity transport required by BCI4. Its observed density is
bounded at fixed e and its observed first-moment functions are locally L1.
The same common time-after-space diagonal therefore passes the product
bound, with the explicit moving-threshold correction when that readout is
used. No uniform estimate for arbitrary cross-time pairs is asserted.

## APT7. Exact current consequences, and the surviving antisymmetric debt

At one common observation let N_h be the bounded-moment matrix built from
nu_h itself, and h_h its UNTAGGED threshold vector. BCI's average-tag formula
gives, on compact original physical thresholds or bounded-readout thresholds,

    limsup_e int |N_h,e h_h,e|
                       <=C[h log(1/h)]^gamma_p.       (APT18)

The original-r version uses the clipped straddling inequality STC1. This
is a new own-population pressure payment; it does not require a velocity
Lipschitz estimate for a_h. If one also invokes FPE/MC to build a normal
nonlinear entropy chart, their original bounded-jump, whole-graph, signed
source, and actual receiving-trace premises remain exactly as stated there.
APT does not silently extend FPE to a new full-tail phase-source class.

Likewise mu+nu_h is dominated by the same actual finite-cohort construction
with an additional unweighted component. Consequently the SYMMETRIC cross
horizontal term satisfies

    limsup_e int |N_mu,e h_h,e+N_h,e h_mu,e|
                       <=C[h log(1/h)]^gamma_p.       (APT19)

It is the pair expansion of the untagged current of mu+nu_h. Its direct
cross-pair formula has the same monotone C(v,w) control.

There is still NO separate estimate for N_mu h_h. The antisymmetric part
retains the original tag-difference debt. For a transparent purely algebraic
check, take mu=delta_-epsilon+delta_+epsilon and nu=delta_+epsilon, and place
the threshold above both velocities. Then

    N_mu h_nu=(2 epsilon arctan(epsilon), 2 epsilon),
    N_nu h_mu=(2 epsilon arctan(epsilon),-2 epsilon).

Their sum is quadratic in epsilon, while each has a linear second component.
This is not an actual-age counterexample; it identifies exactly the canceled
and uncanceled algebra. Finite decomposition into actual source cohorts does
not by itself remove this antisymmetric original-chart term.

Finally, APT4 is only ordinary-time population domination. It gives no new
source receiving-log trace, no bound for the nonlinear FPE signed source
paired with original U, and no favorable signed entropy production. Those
are separate from the positive pressure theorem proved here.

## Source ledger and novelty

- PTC, ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
  blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca: fixed-time positive-age spatial
  concentration of the original predictable-row law.
- BCI, ../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md,
  blob 6df7a4e034721f2202fc7cced87ae58b2c8909b8: bounded-readout conditional
  pressure potential, local transport, and the legal observation diagonal.
- LMT, ../2026-11-02-evening/entropy_linear_age_martingale_tilt_chart.md,
  blob 40de10f98b32229ca3356010845e08fc4632d8e8: actual distinguished-source
  augmentation and its postsource future; source-conditioned moment argument.
- LAC, ../2026-11-02-evening/entropy_logarithmic_age_source_and_chart_budget.md,
  blob e66b02c47e844a23d47258155a76a595dac243a4: exact age, Poisson moments,
  normalization, and the distinct actual receiving source trace.
- PAP, root_positive_age_full_tail_pressure_decay.md,
  blob a647e4ba5665a03d624542c73d6998209e75d812: left-event/first-exit method.

The new steps are the positive quadratic age majorant, its one-source versus
O(h) two-source decomposition, the actual finite-count pressure potential,
and positive-age concentration of the past-source left law at scale h log(1/h).
The full original-chart antisymmetric age-current problem remains explicit.
