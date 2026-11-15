# Padded upper-proposal histories and the exact remaining impulse current

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **PPH**, version 1.
Status: auxiliary same-law augmentation and exact current ledger.
No conditional spatial communication estimate is obtained.

This tests a change of observation suggested by LHP: reveal the times
and unsigned marks of a finite-rate UPPER proposal process, including
independent proposals before the actual birth. The padding really does
remove birth-time information from this proposal history. Conditional
impulses remain, however. They give the same stable-order noise clock
as NAC, not a bounded clock as the observation noise tends to zero.

The independent worker /root/independent_route concurrently checked the
fresh-padding independence and identified the atomic-impulse interface.
The ground-reference and homogeneous-risk formulas below were derived
by the author. This is not an application of the Hilbert-factor theorem
to a conditional process with deterministic-time jump atoms.

## 1. Exact native input and a reference representation

Work at one fixed classical NLA stage. The ORIGINAL physical row is
increment-even, lambda <= q(t,x,v,w) <= Lambda, against the complete
symmetric stable measure nu(dw)=c_(d,sigma)|w|^(-d-sigma)dw,
0<sigma<2. Nothing is truncated in the physical law. Let

    D_w phi(v)=[phi(v+w)+phi(v-w)]/2-phi(v),
    L_q phi=int q(t,x,v,w)D_w phi(v)nu(dw).

The natural law uses the fixed Student ground g and
V_q=L_q g/g. NLA proves |V_q|<=C and the whole-prefix ground density.
Use the retained literal source of LHP version 4, blob
`3b257f6b31c4ba29b7e4ce56296dc365ef09d7e6`:

    B_i^ret(ds,dx,dv)=beta_(s,i)(dx)ds r_e(v)dv,
    beta_(s,i)(K_x)>=b_*>0,       a.e. s in [a,b],
    supp beta_(s,i) subset K_x,   i=0,1.             (PPH1)

Here r_e is the fixed positive exponentially decreasing receiver;
the fixed thinning constant is included in beta. The per-s color
condition, not merely its integrated consequence NCM1, is required.
It is inherited from DCA/FPC and the compact prebirth argument made
explicit in LHP4. The original immutable bit and the full continuation
under Q^g are unchanged. All native nonnegative error/work bounds pass
to this retained source by domination.

For a convenient ORIGINAL-row reference, set

    Z_0=int r_e(v)/g(v)dv,
    rho(v)=r_e(v)/(Z_0 g(v)),       a_g=1/Z_0.

The integral is finite, rho is a probability with exponential moments,
and rho(v)g(v)/a_g=r_e(v). Start the original q law from beta_s tensor
rho, and multiply every prefix born at s by

    Z_(s,t)=g(V_t)/a_g
               exp[-int_s^t V_q(r,X_r,V_r)dr].       (PPH2)

This is EXACTLY the retained Q^g law in (PPH1), including its initial
receiver and all later jumps. Indeed the usual conditional ground
density g(V_t)/g(V_s) is multiplied by r_e(V_s)/rho(V_s)=g(V_s)/a_g.
Thus Z_(s,t)<=C uniformly, and Z_(s,t)>=c_K>0 whenever the final
velocity is in a fixed compact K. This reference construction does
not claim that Q^g has an even row.

## 2. Fresh padding gives a common birth-history law

Fix 0<eta<1, and take a Borel representative half-space E for the
pairs {w,-w}. On [a,T] times {w in E: eta<|w|<=1}, sample a Poisson
process Pi^eta with intensity

    dt 2(Lambda-lambda)nu(dw).                       (PPH3)

It is sampled independently of (S,I,X_S,V_S), and of the other
driving noises. Only its points AFTER the actual birth S act on the
physical path. Earlier points are independent padding, with no
physical effect. At a point (t,w), accept with probability

    a_q(t,x,v,w)=(q(t,x,v,w)-lambda)/(Lambda-lambda),

then choose +w or -w with equal probability. The acceptance and sign
are NOT observed. If Lambda=lambda no process is needed. Between
these proposals use the even row

    q_c=q-(q-lambda)1_(eta<|w|<=1).                  (PPH4)

Thus q_c=lambda on this annulus and equals q on both complementary
mark regions, including the full tail. The total original generator
is exactly T_v+L_q. At a classical stage the usual Poisson realization
or equivalent conditional transition construction realizes the same
common law. No estimate compares this law to another physical row.

Let H_t=Pi^eta restricted to [a,t]. Its reference law R_(eta,t) is
independent of the complete birth data, including S and I. This
remains true even though the PHYSICAL path uses only points after S.
In particular the source at physical time s has the exact factor

    R_(eta,s)(dh) beta_(s,i)(dx) r_e(v)dv.           (PPH5)

The receiving-velocity ground tilt at the birth does not affect that
factor. Keeping the actual prebirth driving history instead of fresh
independent padding would not prove (PPH5). After positive physical
evolution the Q^g marginal law of H_t need NOT equal R_(eta,t), nor
need it be independent of I. All following conditional measures are
unnormalized measures disintegrated AGAINST the reference R, so this
distinction is retained exactly.

## 3. Conditional ground evolution and its finite reaction clock

Fix a proposal history prefix. Between its points the weighted law
from (PPH2) evolves under

    T_v+L_(q_c)^g+U_eta,
    U_eta=(L_(q_c)g-L_qg)/g
         =-int_(eta<|w|<=1)(q-lambda)D_wg/g nu(dw). (PPH6)

Here L_(q_c)^g is the conservative ground transform, including its
canonical compensated small-jump drift. At a proposal its positive,
generally NONconservative receiving operator is

    P_w^g phi(z)=(1-a_q(z,w))phi(z)
       +(a_q(z,w)/2)[g(v+w)/g(v) phi(x,v+w)
                         +g(v-w)/g(v) phi(x,v-w)]. (PPH7)

Its mass multiplier is

    m_w=P_w^g1=1+a_q D_wg/g.

The Student ground has bounded relative first and second derivatives
and a bounded log Hessian. Consequently, for |w|<=1,

    |m_w-1|<=C|w|^2,    m_w>=c>0,
    |U_eta|<=C int_(|w|<=1)|w|^2 nu(dw)<=C,        (PPH8)

uniformly in eta and in the classical row. The reference compensator
also gives

    U_eta+int_E 2(Lambda-lambda)(m_w-1)
                    1_(eta<|w|<=1)nu(dw)=0.        (PPH9)

Thus averaging over the reference histories restores the conservative
full Q^g generator exactly. There is no missing ground-mass debit.
Although the proposal count diverges as eta tends to zero, the random
sum of |w|^2 has uniformly bounded exponential moments on a fixed
horizon: its Poisson exponent is bounded by
C int_(|w|<=1)(exp(c|w|^2)-1)nu(dw). This statement concerns the
reference process; the bounded prefix density (PPH2) transfers any
nonnegative expectation upper bound to the actual finite native law.

Equivalently one can normalize every history fiber and work with
actual Q^g histories, but then the state-dependent proposal rate is
the reference rate times m_w. Treating that normalized history as
a state-independent Poisson observation would be incorrect.

The actual large jumps can additionally be recorded and subtracted
as in LHP. Their Q^g total rate is bounded, and their history current
has the already proved C times risk upper bound. The observed
proposal process is independent of any such additional driving noise
in the original-row reference. This does not make the resulting
actual large-jump record independent of the bit.

## 4. Exact refit at an observed impulse

For one incoming history fiber let mu_- be its finite tagged phase
measure, and mu_+=(P_w^g)^*mu_-. Fix one common observation kernel
C, with no change of auxiliary variables or field. For a predictor p,
write R_+(p) and R_-(p) for its squared losses in mu_+ C and mu_- C.
Let p_+,p_- be their own Bayes predictors, and E_+,E_- their minimum
losses. The exact homogeneous projection identities are

    E_+-E_-=[R_+(p_+)-R_-(p_+)]
                   +||p_+-p_-||^2_(mu_- C),

    E_+-E_-=[R_+(p_-)-R_-(p_-)]
                   -||p_+-p_-||^2_(mu_+ C).        (PPH10)

No equal-mass assumption is used. They follow by expanding the square
and using the appropriate conditional-mean orthogonality. The same
identities hold for minimization over any one fixed linear predictor
space, such as LHP's finite-degree conditional polynomials. Incoming
and receiving history fibers may have completely different optimal
coefficients; the pulled-back receiving polynomial still belongs to
that same fixed space on the incoming fiber.

In particular the reverse-time loss has the upper bound using the
RECEIVING predictor in the first line. Replacing it by the incoming
predictor while discarding the second line's refit term has the wrong
sign. Conditioning on the entire future proposal history also does
not permit an adapted compensator to be used for that future-dependent
predictor. The reference-prefix formulation (PPH5)--(PPH10) avoids
that substitution.

## 5. Noise-averaged impulse comparison: the precise remaining clock

Use the same LHP observation, after its actual large-jump correction:

    F=X^o+tau V^o+epsilon Z,     D=V^o-Y,

where Z is a standard Gaussian and Y has the fixed positive receiver
density with a bounded log Hessian. The whole observed history is
retained. At an unrecorded accepted small proposal the phase increment
is (X^o,V^o)->(X^o,V^o+-w), so its output shift is (tau w,w).

For ANY fixed nonnegative squared-loss integrand, transfer the two
physical shifts to the independent auxiliary variables. The product
of the + and - density ratios is bounded below by

    exp[-C|w|^2-C tau^2|w|^2/epsilon^2].            (PPH11)

The ground ratio contributes C|w|^2 by its log Hessian; Y contributes
the same type of term; the Gaussian product is explicit. The arithmetic
mean dominates the geometric mean. Since 0<=a_q<=1 and the SAME
incoming a_q multiplies the two signs, (PPH7) therefore gives

    R_+(p)>=exp[-kappa_w] R_-(p),
    kappa_w=C(1+tau^2/epsilon^2)|w|^2,             (PPH12)

for every predictor p, independently of its degree, phase center,
history, and the measurable row. Taking infima, or retaining the
first refit in (PPH10), gives

    E_--E_+ <=(1-exp[-kappa_w])E_-
       -(exp[-kappa_w])||p_+-p_-||^2_(mu_- C)
    <=C min(1,(1+tau^2/epsilon^2)|w|^2) E_-.       (PPH13)

All integrals in this comparison are against the complete incoming
finite measure and actual receiving observation, with g included.
No favorable mark is discarded. Integrating against (PPH3) yields

    reverse proposal current
      <=C[1+(tau/epsilon)^sigma] E,                (PPH14)

uniformly as eta tends to zero. This is precisely NAC's stable-order
clock; its proof uses the split |w| approximately epsilon/tau, not
the divergent proposal count. The bounded reaction (PPH8) and actual
large-history clock add only C E. For a joint Gaussian covariance
Sigma the same proof replaces tau^2/epsilon^2 by
||Sigma^(-1/2)B_tau||^2, B_tau w=(tau w,w). In the natural kinetic
power schedule of CGN this again has the critical size 1/tau after
stable-mark integration. Padding alone has not improved that rate.

At fixed positive observation noise all quantities above are finite;
finite history/moment localization and LHP's fixed-noise operator
domination justify the polynomial identities. Bounds (PPH8) and
(PPH14) are independent of the localization and the proposal cutoff.
They do not justify a zero-noise limit with an integrable clock.

## 6. The exact birth floor survives padding

At a literal first birth the extra actual-large-jump history is empty.
The padded history has the common factor (PPH5). On a fixed buffered
coarse strip 0<tau_0<=tau<=tau_1 and compact output box, the density
from a compact source position x is

    tau^(-d) E_Z[r_e((f-x-epsilon Z)/tau)
                  rho_Y((f-x-epsilon Z)/tau-d)].   (PPH15)

Restrict |Z|<=1. For 0<epsilon<=1 this is bounded below by one
positive constant, uniformly in x in K_x, tau in the buffered strip,
and the row/cutoff/history. By (PPH1), for almost every source time
s BOTH colored source densities dominate c b_* times the SAME
reference history measure times Lebesgue measure on that box.
For any predictor p=p(s,h,f,d),

    n_0 p^2+n_1(1-p)^2 >= n_0 n_1/(n_0+n_1)
                              >=min(n_0,n_1)/2.

Integration gives a structural positive coarse source floor, uniform
in the proposal cutoff and in 0<epsilon<=1. Neither the observed
physical birth time nor the padded proposal history reveals the bit
at birth. This conclusion would fail from integrated color balance
alone, which is why LHP4's stronger same-time source input is explicit.

## 7. A useful zero-shift distinction, and the unresolved action

If the observation is ONLY corrected position X^o (or X^o plus
independent spatial noise), a proposal does not move that observation.
For the original-row Markov operator its spatial/color marginal is
unchanged exactly. For (PPH7), the squared-loss integrand is independent
of v, and

    P_w^g Phi=(1+a_q D_wg/g)Phi.

Its reverse current is then <=C|w|^2 times the loss, with no inverse
noise factor. This does not prove the desired communication: the
coarse product-birth lower bound (PPH15) uses the ballistic coordinate
X^o+tau V^o, and cannot be substituted into a pure-position risk.

At smooth positive spatial noise, writing m_i(x),j_i(x) for the
conditional corrected-position density and its V^o flux, and
u=m_1/(m_0+m_1), the TRANSPORT contribution to the spatial Bayes-risk
derivative is exactly

    -2 int [j_1-u(j_0+j_1)].grad_x u dx.            (PPH16)

The corrected exponential moments make the flux integrable at fixed
noise. The formula follows by differentiating the homogeneous Brier
perspective and integrating the two continuity equations. It leaves
the same latent spatial covariance as the existing signed-current
routes. No absolute bound by native fidelity/work is supplied.

Thus the new usable facts are the exact common birth-history factor,
the finite ground reaction despite infinitely many possible small
proposals, and the complete receiving-predictor impulse ledger. To
close this approach one still needs a genuinely native integrated
estimate for the conditional ballistic/spatial covariance or for
the favorable refits in (PPH13), strong enough to beat its critical
noise clock. Observing proposals does not make the conditional process
a classical kinetic equation with a bounded Hilbert mark factor: its
fixed history has deterministic-time/mark impulses, and those impulses
are exactly the terms retained here.

## Exact supporting sources

- NLA v2, `../../2026-11-13-continuation/notes/
  natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- FPC, `../../2026-11-09-signed-current/notes/
  first_product_source_cohort_native_ledger.md`,
  blob `df7c59b45683c4dee3b570780eceb1469e283adc`.
- DCA, `../../2026-11-09-signed-current/notes/
  deterministic_first_source_ages_and_paid_copy_faces.md`,
  blob `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`;
  its same-time source audit is blob
  `1de557cebff63fc0238d28bca9280fe9c7369219`.
- LHP v4 and its narrow source-interface audit,
  `../audits/alternate_audit_large_history_same_time_source_binding.md`,
  blob `7b5b5551cad3787a594e8a8b5f870dcc2f4e9614`.
- NAC, `lag_noise_averaging_bounds_the_small_current_at_a_power_cost_in_the_fixed_floor.md`,
  and CGN, `lag_changing_gaussian_noise_gives_a_power_clock_but_not_a_critical_kernel_clock.md`;
  the new impulse calculation reproduces their clock and does not
  replace their actual observation by another field.
