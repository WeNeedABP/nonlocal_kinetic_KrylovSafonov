# Expanding logarithmic layers give local Hölder continuity in the radial class

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written proof; independent audit requested.
Abbreviation: RLH.

ROD gives uniform decay of the oscillation on a radial core, but does
not by itself control arbitrarily close radii inside that core. This
note closes that microscopic gap. It uses geometrically expanding
small logarithmic layers, polynomial overshoot moments, and the
finite-chain coupling argument of LOG6. Exponential overshoot moments
are neither assumed nor used after the small-scale rescaling.

The conclusion is a uniform Hölder estimate for the full proper
class of smooth stationary profiles which depend only on the
regularized kinetic radius inside a fixed core. The unrestricted
kinetic regularity target is not proved.

The original-to-logarithmic source interface is exactly ROD5--6.
Its pointwise source is obtained by first truncating the TRUE
velocity tail, extending only local inner-extremal inequalities
by classical continuity, and then restoring the bounded auxiliary
radial tail. The resulting forcing is H+C Lambda M (with the
fixed core geometry included in C). Nothing in this local renewal
argument adds a continuity assumption on the actual far exterior.

## RLH1. Exact radial measure and its uniform weak scaling

Retain q=1+sigma, 0<sigma<2. Let mu_a(d tau)=m_a(tau)d tau be the
exact logarithmic stable radial measure for 0<=a<=1, including the
sphere area. Thus m_a=|S^(d-1)|W_a, with W_a from ROD11. Define

    v_a(t)=[e^(2q t)-1+a^(2q)]^(1/q)-a^2,
    N_a(t)=mu_a([t,infinity))
           =(|S^(d-1)|/sigma) v_a(t)^(-sigma/2),
    alpha_0=sigma/(2q),       alpha_1=sigma/2.          (RLH1)

In particular 0<alpha_0<=alpha_1<1. The formula for N_a is exact:
tau>=t corresponds to physical radial mark |y|>=sqrt(v_a(t)),
whose stable measure is |S^(d-1)|v_a(t)^(-sigma/2)/sigma.

For 0<t<=u<=1,

    c (u/t)^(-alpha_1) <= N_a(u)/N_a(t)
                                  <=(u/t)^(-alpha_0), (RLH2)

where c=e^(-q sigma) is one valid choice. Also, uniformly in a,

    c N_a(t)/t<=m_a(t)<=C N_a(t)/t             for t<=1,
    c t^(-alpha_0)<=N_a(t)<=C t^(-alpha_1)     for t<=1,
    N_a(u)/N_a(t)<=C (u/t)^(-alpha_0)           for u>=t, t<=1.
                                                                  (RLH3)

To verify these claims, set h=a^2 and
F_h(v)=(h+v)^q-h^q. Its logarithmic derivative satisfies

    1<=v F_h'(v)/F_h(v)<=q,

because
`v(h+v)^(q-1)<=F_h(v)<=qv(h+v)^(q-1)`.
Thus for A>=1, A<=F_h(Av)/F_h(v)<=A^q. Meanwhile the ratio
`(e^(2qu)-1)/(e^(2qt)-1)` lies between u/t and e^(2q)u/t on
0<t<=u<=1. Inverting F_h and using RLH1 gives RLH2.

The exact density satisfies

    m_a(t)/N_a(t)
       =sigma e^(2qt)/[v_a(t)(a^2+v_a(t))^(q-1)].

The denominator is between (e^(2qt)-1)/q and e^(2qt)-1, giving
the first line of RLH3. The bounds on N_a follow from v_a(t)>=ct
and v_a(t)<=Ct^(1/q), as in ROD12. For u>1 use the uniform
exponential tail N_a(u)<=C e^(-sigma u), the fixed lower bound on
N_a(1), and RLH2 between t and 1. The elementary bound
`e^(-sigma(u-1))<=C u^(-alpha_0)` completes the last line of RLH3.

Two additional consequences, used below, are

    mu_a([t,2t])>=(1-2^(-alpha_0))N_a(t)     if 2t<=1,
    integral_0^(t/4) tau mu_a(d tau)<=C t N_a(t),
    N_a(t/4)<=C N_a(t)                      if t<=1.   (RLH4)

The annular bound follows from the upper inequality in RLH2.
The small first moment is at most integral_0^(t/4)N_a(u)du;
use the reversed lower inequality of RLH2 and alpha_1<1. All
constants in this section depend only on d,sigma.

## RLH2. Freezing the regularization ratio on a local log interval

If a' lies between a/c_0 and c_0 a, with fixed c_0>=1 and both
parameters in [0,1], then

    C^(-1)m_a(t)<=m_(a')(t)<=C m_a(t)       for every t>0, (RLH5)

where C depends only on sigma,c_0. If a=0, the condition means
a'=0, and the assertion is exact. For a>0, it suffices to consider
a'=c a with 1<=c<=c_0. Direct integration of F_h' gives

    F_h(v)<=F_(c^2h)(v)<=c^(2(q-1))F_h(v).

Convexity and inversion therefore give
`c^(-2(q-1))v_a(t)<=v_(ca)(t)<=v_a(t)`.
Hence their N functions are comparable. Their densities are then
comparable for t<=1 by RLH3, and for t>=1 by the uniform exponential
tail estimates already proved in LSB/ROD.

In ROD's logarithmic coordinate, a(z)=(r/rho_*)e^z. On any interval
of length at most one, a(z) changes by a factor at most e. Thus all
auxiliary rows there are bounded above and below by fixed multiples
of one reference measure mu_a. The reference parameter may depend
on the interval; every constant below is uniform in a in [0,1].

## RLH3. Local logarithmic statement to be proved

Let u be bounded by M on the entire past (-infinity,z_*], with a
finite individual Lipschitz constant there. Suppose on

    I=[z_*-c_*,z_*],            c_*=1/16,

a Borel one-sided row has density n(z,tau) satisfying

    lambda_* m_a(tau)<=n(z,tau)<=Lambda_* m_a(tau),
    |L u(z)|<=G,
    L u(z)=integral_0^infinity[u(z-tau)-u(z)]n(z,tau)d tau.
                                                                  (RLH6)

Here 0<lambda_*<=Lambda_* are fixed and a is any reference parameter
in [0,1]. Then there are theta>0 and C<infinity depending only on
d,sigma,lambda_*,Lambda_* such that

    |u(z_*)-u(z_*-h)|<=C(M+G)h^theta                 (RLH7)

for 0<h<=c_*. Values at arbitrary overshoots below I are controlled
only by the full bound M. The equation is not assumed there.

Extend n below I, if needed for construction, by lambda_*m_a. Use
only the finite-mark-cutoff process with jumps tau>=epsilon. The
omitted generator part has absolute size at most

    e_epsilon<=C Lambda_* U_1 epsilon^(1-alpha_1),      (RLH8)

where U_1 is this fixed u's individual Lipschitz constant. This
follows from m_a(t)<=C t^(-1-alpha_1), uniformly in a. We will let
epsilon decrease only after proving the estimate for the fixed u,h.

## RLH4. Fresh overshoots have a bounded polynomial moment

Let 0<t<=1/2 and suppose the starting distance above a stopping
level b is at most t. The independent baseline jumps with density
lambda_*m_a on [t,2t] force crossing on their first arrival. By
RLH4, their rate is at least lambda_* c_ann N_a(t), where
c_ann=1-2^(-alpha_0)>0. Thus

    E T_b<=[lambda_*c_ann N_a(t)]^(-1).                 (RLH9)

This holds whenever epsilon<t. Before exit the coefficient bounds
in RLH6 suffice; the extension below the level is irrelevant.

For the overshoot D=b-X_(T_b)>=0, a terminal D>yt requires a jump
larger than yt. Compensation for the finite proposal chain and the
last line of RLH3 give

    P(D>yt)<=C (Lambda_*/lambda_*)y^(-alpha_0),
                                                    y>=1. (RLH10)

Choose eta=alpha_0/2. Integrating this tail gives

    E(1+D/t)^eta<=B,                                  (RLH11)

where B is a finite structural constant independent of t,a,epsilon,
and the starting distance in (0,t]. One explicit choice is
`B=2^eta+eta A_tail/(alpha_0-eta)`, where A_tail is the constant
on the right of RLH10. Only a polynomial moment is asserted. An
exponential moment of D/t would generally not be uniform here.

## RLH5. A one-jump minorization at the small scale

Fix an integer Q>=4, to be chosen in RLH6. Let s>0 with 2Qs<=1/8,
and suppose the starting distance above a level b is in
[s,(Q-1)s]. Assume epsilon<=s/4.

On the interval J_s=[s,(Q+2)s], the density lower bound and
RLH2--3 provide a uniform baseline density

    d_s=d_Q N_a(s)/s,
    d_Q=lambda_* c_density c_weak (Q+2)^(-1-alpha_1)>0. (RLH12)

Here c_density and c_weak are the lower constants in RLH3 and RLH2.
The baseline rate is d_Q(Q+1)N_a(s). Dominate the remainder by
Lambda_*m_a-d_s1_(J_s), which is nonnegative.

The proposed total small jump size for marks below s/4 has mean
rate at most C_small Lambda_* s N_a(s), and the rate of remainder
proposals with marks >=s/4 is at most
C_large Lambda_* N_a(s), by RLH4. Choose

    t_s=c_time/N_a(s),
    c_time=1/(8 C_small Lambda_*).

With probability at least one-half, the proposed total small size
by t_s is <=s/4. The event that no other large mark is proposed has
probability at least exp(-C_large Lambda_*c_time). These proposal
events are independent of the separate baseline process.

Before its first baseline jump, the actual distance above b is in
[3s/4,(Q-1)s]. Every intended overshoot y in [s,2s] is obtained by
a baseline mark of size current_distance+y, which lies in J_s.
The mark-to-overshoot Jacobian is one. The exact argument of LOG4,
now at scale s, therefore gives

    Law(D)>=e_Q Uniform[s,2s],
    e_Q=(1/2)d_Q c_time
           exp[-(C_large Lambda_*+d_Q(Q+1))c_time]>0.  (RLH13)

Replace e_Q by min(e_Q,1/2) if desired. This probability is uniform
in a,s,epsilon and the Borel state dependence. Controlling the
entire proposed small size, not just the accepted size, again
prevents feedback from conditioning the landing density incorrectly.

## RLH6. Expanding layers and their normalized residual chain

Choose a fixed integer Q>=4 so large that

    Q^(-eta)<=1/4,
    B<=(Q-1)^eta/8.                                    (RLH14)

This is possible because the fresh-overshoot constant B in RLH11
does not depend on Q. Using jumps at the whole next-layer scale in
RLH9, instead of estimating the crossing time by Q small jumps,
is essential for this independence.

For 0<h<c_*/Q, put

    s_n=hQ^n,
    b_n=z_*-(s_n-h),
    N=floor(log_Q(c_*/h)).                             (RLH15)

Then s_N is in (c_*/Q,c_*], and b_N>=z_*-c_*. Starting points
z_* and z_*-h have normalized initial overshoots 0 and 1 below
b_0=z_*, with normalization s_0=h.

Let e_n=(b_n-X)/s_n. From level n to n+1 the distance between
levels is (Q-1)s_n. Thus the normalized transition is

    if e_n>=Q-1:
       e_(n+1)=[e_n-(Q-1)]/Q;
    if e_n<Q-1:
       run to first crossing of b_(n+1),
       e_(n+1)=D/(Q s_n).                             (RLH16)

The deterministic branch is exact when the next level has already
been crossed. In the random branch the starting distance is at
most (Q-1)s_n<Qs_n, so RLH11 with t=Qs_n gives

    E V(e_(n+1))<=B,        V(e)=(1+e)^eta.             (RLH17)

All n<N have 2Qs_n=2s_(n+1)<=1/8, as required. For the small
set C=[0,Q-2], the starting distance is in [s_n,(Q-1)s_n], so
RLH13 gives a common minorization

    P_n(e,.)>=e_Q nu_Q(.)       for e in C,
    nu_Q=Uniform[1/Q,2/Q].                            (RLH18)

The normalization converts Uniform[s_n,2s_n] to this same nu_Q
at every layer. The Lyapunov estimate is

    P_n V<=B                      on C,
    P_n V<=V/4                    outside C.          (RLH19)

For Q-2<e<Q-1 use RLH17 and RLH14. For e>=Q-1 the special choice
V(e)=(1+e)^eta gives the exact deterministic identity
`V([e-(Q-1)]/Q)=Q^(-eta)V(e)`.

The pair return/coupling proof in LOG6 now applies verbatim to these
verified inequalities: outside C x C the sum V(e_1)+V(e_2) contracts
by at most one-half; its return time has a bounded 2-exponential
moment; the common minorization supplies an independent success
coin at every return; failed cycles have uniformly bounded
2-exponential moments. Explicitly, replace b_L by B and e_0 by e_Q
in LOG14--17. This produces kappa>1 and a constant C such that

    P(the two normalized chains have not coalesced after n steps)
                                      <=C kappa^(-n),  (RLH20)

for 0<=n<=N, uniformly in h,a,epsilon and the Borel row.

Only the first N transitions are needed. If an infinite sequence is
desired for the return-time proof, extend the normalized transition
kernels after step N by repeating any one of the verified small-scale
kernels. This is an auxiliary common continuation for both copies;
it does not assert weak-scaling bounds at physical scales exceeding
one, and it does not change the first N transitions or RLH20.

Before each nontrivial crossing, both physical processes remain
inside I. An arbitrary large overshoot below I is retained in the
chain; subsequent already-passed levels use the deterministic branch.
No coefficient comparison or equation outside I is used in any
stopped generator identity.

## RLH7. Rewards, finite-cutoff error, and the local Hölder exponent

At each crossing, let R_n(e) be the expected integral of the
truncated generator of u up to the next layer, or zero in the
deterministic branch. The source bound and RLH9 give

    |R_n(e)|<=C(G+e_epsilon)/N_a(s_(n+1))
             <=C(G+e_epsilon)s_(n+1)^(alpha_0).         (RLH21)

The last inequality is the lower bound on N_a in RLH3. This records
the source relative to its actual local jump rate; auxiliary time
has not been mistaken for a fixed layer count.

Finite-chain Dynkin identities telescope exactly as in ROD7--8.
Once the normalized overshoots coincide, their physical positions
at that common level also coincide, and all subsequent deterministic
reward functions cancel. Terminal values at arbitrary overshoots
are bounded by M. Hence

    |u(z_*)-u(z_*-h)|
      <=C M kappa^(-N)
       +C(G+e_epsilon)sum_(n=0)^(N-1)
                                      s_(n+1)^(alpha_0)kappa^(-n).
                                                                  (RLH22)

Replace kappa, if necessary, by
`kappa_0=min(kappa,Q^(alpha_0/2))>1`, weakening RLH20. Then
Q^(alpha_0)/kappa_0>1, so the geometric series in RLH22 is at most

    C s_N^(alpha_0) kappa_0^(-N)<=C kappa_0^(-N).

Set theta=(log kappa_0)/(log Q)>0. Since N is the integer in
RLH15, `kappa_0^(-N)<=C h^theta`. Let epsilon decrease to zero,
with epsilon<=h/4, for the fixed u,h and finite domain. RLH8 then
vanishes, with no uniform derivative bound and no process-limit
argument. This proves RLH7 for h<c_*/Q. For larger h<=c_*, the
trivial bound 2M proves the same assertion after increasing C.

Thus the local log exponent is positive, uniformly in the reference
regularization ratio a. The proof used polynomial moments after
rescaling, retained arbitrary terminal overshoots, paid the actual
source clock, and kept the small-mark truncation until the last
step for each fixed function.

## RLH8. Uniform radial Hölder estimate, including the microscopic scales

Return to the exact stationary radial proper class of ROD1. Use its
bounded extension u, exact Borel selected row, and source bound B.
On a local interval of length c_* ending at any z_*>=1, the original
ratio a(z) changes by a factor at most e, so RLH5 gives RLH6 with
lambda_*=c lambda, Lambda_*=C Lambda. The full source bound there
is at most B. These constants are independent of r, the shape,
and z_*.

Let rho_*=R_0/4 as in ROD and R_1=rho_*/e. For any r<=rho_1<=rho_2
<=R_1, ROD and RLH imply, with a common structural constant A,

    |b_r(rho_1)-b_r(rho_2)|<=A(M+H)rho_2^beta,
    |b_r(rho_1)-b_r(rho_2)|
          <=A(M+H)[log(rho_2/rho_1)]^theta
                                     if log(rho_2/rho_1)<=1. (RLH23)

Here beta is ROD's positive exponent. The second estimate for log
gaps above c_* follows from the bounded norm after increasing A;
the local argument is needed only for arbitrarily small gaps.

Put delta=rho_2-rho_1. If the log gap is at most one, it is bounded
by e delta/rho_2. Interpolate the two estimates using the elementary
inequality min(A_1,A_2)<=A_1^t A_2^(1-t), with

    alpha_rad=beta theta/(beta+theta),
    t=theta/(beta+theta).

The powers of rho_2 cancel exactly, giving

    |b_r(rho_1)-b_r(rho_2)|
                      <=C(M+H)|rho_2-rho_1|^(alpha_rad). (RLH24)

For a log gap larger than one, delta>=(1-e^(-1))rho_2, so ROD's
first bound gives the same conclusion directly. This proves a
uniform ordinary Hölder estimate on the full interval [r,R_1],
including separations much smaller than r.

Finally the actual kinetic radius has the uniform modulus

    |rho_r(x,v)-rho_r(x',v')|
                      <=|v-v'|+|x-x'|^(1/q).           (RLH25)

The velocity part is the exact 1-Lipschitz estimate. For fixed v,
rho_r^q is the Euclidean norm of x and the fixed coordinate
(|v|^2+r^2)^(q/2), hence is 1-Lipschitz in x; taking the 1/q
power gives the second term. Combining RLH24--25 yields

    |f_r(x,v)-f_r(x',v')|
          <=C(M+H)|(x,v)-(x',v')|^(alpha_rad/q)        (RLH26)

whenever both radii are <=R_1. The profile is stationary, so the
same Euclidean exponent holds when time is included.

For 0<r<=R_1/4, the fixed phase box

    B_(R_1^q/4) x B_(R_1/4)

lies in this radial core, independently of r. Thus RLH26 is a
uniform genuine interior Hölder estimate on a fixed neighborhood
of the origin for this entire proper class of exact solutions.

## Scope, dependencies, and remaining target

This closes ROD's explicitly stated microscopic gap. Within the
stationary radial class, arbitrary changing logarithmic profiles,
rapid oscillations inside a regularized core, diagonal varying
periods, and remote sign blocks cannot produce a fixed-parameter
failure of every positive Hölder exponent while the original data
norms stay bounded. No shape derivative bounds are imposed.

The radial identity inside a fixed core and stationarity remain
essential hypotheses of this theorem. General transport-active,
nonradial, or time-dependent solutions are outside its scope.
The exponent is explicit through the layer constants, but no sharp
dependence on ellipticity contrast is claimed. In particular the
positive result does not negate FPL's linear-in-contrast upper
restriction on any possible general theorem.

Dependencies: LOG6's elementary abstract return/minorization proof,
frozen LOG blob `4b93ff0dbfb766990d28cbdd9ac4a773b9bf067c`; ROD's
radial reduction, selected Borel row, and center oscillation decay,
frozen blob `fecc4cae53cb914e80513615b27ab8f5ce1e0007`. All new
weak-scaling, polynomial overshoot, local-rate source, and expanding
layer estimates have been reconstructed above. No external regularity
theorem or infinite-activity process existence result is imported.
