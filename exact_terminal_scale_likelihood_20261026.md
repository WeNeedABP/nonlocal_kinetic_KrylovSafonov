# Removing terminal scale overshoot from the steering likelihood exponent

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

This sharpens the exponent used by RCS and ONC. The geometric stage
exponent is allowed to depend deterministically on the target width,
while EVERY construction still ends in the SAME fixed observation-clock
interval. No original jump is removed. All dimensions are allowed for
the steering probability; the crossing conclusion of ONC remains d=1.

Complete inputs read: OCG `one_coordinate_geometric_steering_20261026.md`,
frozen `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`; RCS
`randomized_clock_steering_20261026.md`, frozen
`d6ae69c632fb709a5f86a89c87ed13eea9f96fd9`; RLM
`sharp_single_reset_likelihood_20261026.md`, frozen
`b43f2fa25dced7ab73272ad5b1c5f6265a262265`; and ONC
`original_nearmeeting_crossing_20261026.md`, frozen
`3bd74faf7845296b431922abec7af44edb8de224`.
Their actual-law, compensated-noise, stopping and classical interfaces
remain unchanged.

## ETS1. The exponent of the unmodified construction

For fixed beta>0, OCG's stage ratio is

    M_k<=C(k+5)r_k^(-1-beta d),
    log(1/r_k)=A(1+beta)^k,    A=log(1/r_0).

If n is the FIRST index with r_n<=l/4, then

    sum_(k<n) log(1/r_k)
      <=[(1+beta)/beta]log(4/l).

The remaining logarithmic factors contribute O(n log(n+5)), which is
o(log(1/l)) because n=O(log log(1/l)). Thus the original RCS second
moment bound can be taken with any exponent

    p>(1+beta d)(1+beta)/beta.                      (ETS1.1)

For its displayed beta=1/(2sigma) and d=1 this is

    p>2+2sigma+1/(2sigma).

The factor 1+beta is a terminal scale overshoot, not a noise exponent.
The following construction removes it.

## ETS2. A terminal radius exactly equal to l/4

Fix beta_max in (0,1/sigma), beta_min=beta_max/2, and

    q_max=1+beta_max,    q_min=1+beta_min,
    a_*=1-beta_max sigma>0.

Choose r_0 structurally small, and let A=log(1/r_0). For small l set

    L=log(4/l),
    n=ceil(log(L/A)/log(q_max)),
    q_l=(L/A)^(1/n),    beta_l=q_l-1,
    r_k=r_0^(q_l^k),    0<=k<=n.

For all sufficiently small l, n>=1, q_min<=q_l<=q_max, and q_l tends
to q_max as l tends to zero. The last assertion follows from

    log(q_l)=log(L/A)/ceil(log(L/A)/log(q_max)).

Most importantly,

    r_n=exp(-L)=l/4                                (ETS2.1)

EXACTLY. All choices are deterministic functions of l. The allowed
upper width l_0 can be decreased structurally so q_l>=q_min throughout
0<l<=l_0.

## ETS3. Pad every schedule to one fixed positive gate

Define the fixed comparison sequence and gate

    rho_k=r_0^(q_min^k),
    G_0=32 sum_(k>=0)rho_k.

Choose r_0 so that r_0^(beta_min)<=1/1024. Then
rho_(k+1)<=rho_k/1024, G_0<64r_0, and

    32 sum_(k>=1)rho_k
      <=32 r_0^(q_min)/(1-r_0^(beta_min))<r_0/24.   (ETS3.1)

For the finite scale list in ETS2 set

    t_0=G_0-32 sum_(k=0)^(n-1)r_k,
    t_(k+1)=t_k+32r_k.

Because q_l>=q_min, each r_k<=rho_k, so t_0>=0. Since n>=1 and r_0
is common to both lists,

    t_0<=G_0-32r_0<r_0/24,    t_n=G_0.             (ETS3.2)

There is no l-dependent shift in the final gate. For the uniform-clock
version independently choose Theta uniform on [0,r_0/16] at time zero
and shift ALL these times by Theta. The final clock A_obs=G_0+Theta is
uniform on the SAME fixed interval for every l. The total initial wait
is at most 5r_0/48, exactly the bound checked in RCS2. Thus on OCG's
global noise event the first-stage separation is at most 17r_0/24<r_0.

Take T_star=65r_0 and r_0<=1/520 as before. Every scheduled stage and
the observation clock lie strictly before T_star. The original start,
exit, and strict-margin conclusions of OCG remain available.

## ETS4. Uniform original-noise and contraction estimates

Use the same e=1/1024 and c_mark=1/512 as OCG. Stage k has length 32r_k,
its reset is active in the first r_k, and its receiving ball radius is

    e_k=c_mark r_k^(beta_l)
                     =c_mark r_(k+1)/r_k.

Use exactly OCG's clipped receiving center, and total reset rate
`((k+5)log2)/r_k`, with at most one tag in each stage. Coordinate 1 is
unchanged. The global original-noise event is controlled as in OCG4
over [0,T_star]. Receiving radii are at most e/2 after the above choice
of r_0, so the same global source-velocity and position margins hold.

For the stage noise events, the conditional original compensator bound
is at most C r_k e_k^(-sigma). Since beta_l<=beta_max and r_k<1,

    sum_(k<n) r_k e_k^(-sigma)
      <=c_mark^(-sigma) sum_(k<n) r_k^(a_*)
      <=c_mark^(-sigma) sum_(k>=0) rho_k^(a_*).

The last sum tends to zero as r_0 tends to zero. For instance it is at
most `r_0^(a_*)/[1-r_0^(a_* beta_min)]`. Choose r_0 still smaller so
the total stage-noise failure is at most 1/16. Choose it also so the
global noise failure is at most 1/16. The sum of no-tag probabilities
is still at most sum_k 2^(-k-5)<=1/16. These choices are uniform in l,
n and Theta. Hence the whole good event has probability at least
13/16>=3/4 under the actual controlled law.

OCG5's transport cancellation is unchanged because it uses only the
identity e_k=c_mark r_(k+1)/r_k. At every stage,

    |Y(t_(k+1))|<=160 r_k e_k
                         =(5/16)r_(k+1)<r_(k+1).

At A_obs it therefore yields |Y|<=r_n=l/4. All original noise remains
active, and on this event the strict margins used by ONC1 hold:
|X_i|<5/8 and |V_i|<11/16.

## ETS5. Exact logarithmic sum and the improved likelihood exponent

The deterministic stage ratio satisfies, uniformly over beta_l in the
fixed compact interval [beta_min,beta_max],

    M_k<=C(k+5) r_k^(-1-beta_l d).

Its full likelihood R_l therefore satisfies RLM4's second-moment bound
`E_P R_l^2<=A_l:=product_(k<n)(1+M_k)`. The exact geometric sum is

    sum_(k<n) log(1/r_k)=(L-A)/beta_l.

Consequently

    log A_l <=(d+1/beta_l)(L-A)+O(n log(n+5)).       (ETS5.1)

The implied constant is independent of l. Since beta_l tends to
beta_max and n log(n+5)=o(L), for every

    p>d+1/beta_max

there is a structural C_p with A_l<=C_p l^(-p) for 0<l<=l_0. Thus,
by first choosing beta_max<1/sigma sufficiently close to 1/sigma,

    FOR EVERY p>d+sigma:
          E_P R_l^2<=C_p l^(-p).                  (ETS5.2)

Constants, the initial spatial-nearness radius r_0/2, and the fixed
observation interval may depend on the chosen p, as well as the usual
structural data. No uniformity as p decreases to d+sigma is asserted.

Applying ONC1's original-law Cauchy--Schwarz argument gives, on this
new but still FIXED clock interval,

    P_original(F_l(A_obs))>=c_p l^p
                           for every chosen p>d+sigma. (ETS5.3)

No controlled law is used after this probability statement in ONC.
Replacing its old gate and exponent by G_0 and p leaves its short
continuation, coarea, receiving-energy and finite-residual proofs
unchanged.

## ETS6. Consequence and exact limitation

In d=1, ONC's finite-residual exclusion consequently improves to

    delta>=c_p (1+R_res)^(-p)
                           for every chosen p>1+sigma. (ETS6.1)

This is an explicit range, not a claim that p is independent of sigma.
For example p=2+sigma is an allowed fixed structural choice.

At the purely formal level of comparing powers, a symmetric cutoff
error B epsilon^(2-sigma) could have a better epsilon power than the
threshold epsilon^(sigma p) for some p>1+sigma precisely when

    2-sigma>sigma(1+sigma),
    0<sigma<sqrt(3)-1.                              (ETS6.2)

This algebra does NOT prove a full-class result even in that range.
The unknown Hessian constant B may force an upper cutoff bound below
the lower cutoff bound imposed by a fixed initial near-extremal gap.
Moreover the needed sign for low-probe truncation is a LOWER velocity
second-difference bound along the probe occupation: its drift changes
from b to b-J_small g. An upper-contact bound at a source point alone
does not supply that estimate. No full residual insertion or uniform
classical derivative bound is obtained here.
