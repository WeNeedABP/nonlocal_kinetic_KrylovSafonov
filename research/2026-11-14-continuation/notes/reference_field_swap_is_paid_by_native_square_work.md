# Moving the same field from physical to reference velocity

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **RFS**, version 1.
Status: proved full-tail square estimate; independent audit requested.

The exact IRA experiment permits replacement of a field evaluated at
the physical velocity V by the SAME field at reference velocity W in
an integrated square. The cost is native jump-square work divided by
the logarithmic normalizer. The absolute terminal-reaction weight is
also allowed. No transport derivative at W is inferred.

## 1. A uniform pointwise kernel domination

Let g(v)=<v>^(-d-sigma), k(w)=exp(-<w>^beta), 0<beta<1, and
K_a(y)=int_a^infinity p_b(y)db/b, a>0. For every v,w with y=w-v!=0,

    g(v) K_a(y) [k(w)+|y||grad k(w)|]
                     <= C g(w)|y|^(-d-sigma).          (RFS1)

The constant is independent of a. Indeed K_a(y)<=C|y|^(-d), so
it suffices to bound, for j=0,1,

    [g(v)/g(w)] |y|^(sigma+j) |D^j k(w)|.             (RFS2)

When |v|>=2|w|+2, |y| is comparable to <v>, and the v factor is
bounded by C<v>^(j-d), hence uniformly bounded because j<=1<=d.
The remaining factor |D^j k(w)|/g(w) is bounded by the fast tail of k.
In the complementary region, |y|<=C<w> and g(v)<=1, so RFS2 is
bounded by C<w>^(d+2sigma+j)|D^j k(w)|. This is also bounded.
The argument includes arbitrarily large physical and reference marks,
and uses no moment assumption on the original parent law.

## 2. Exact same-field square bound under IRA

Let B(t,x,v) be any bounded measurable field for which the displayed
native square work is finite. It may be the original native field,
a velocity regularization, or another field with an established
SAME-law work estimate. Define

    Gamma_Q B(t,x,v)
       =int q(t,x,v,y) g(v+y)/g(v)
                       |B(t,x,v+y)-B(t,x,v)|^2 nu(dy),
    E_B(t)=int g(v) Gamma_Q B(t,x,v) dM_t(x,v,i).        (RFS3)

The original row has q>=lambda>0; no symmetry or derivative of q is
needed for the following comparison. Use IRA's ENTIRE population and
its actual reference variables, original weights, output F, and
zeta=log(tau_*/tau). Then RFS1 and h(F)<=1 imply

    E_N |B(t,X,W)-B(t,X,V)|^2 <= C E_B(t)/zeta,         (RFS4)

    E_N [|(W-V).grad log k(W)|
                |B(t,X,W)-B(t,X,V)|^2]
                                      <= C E_B(t)/zeta. (RFS5)

The independent Gaussian floor integrates out positively and has no
effect on the constants. All reference ages from A_0 tau to infinity
are retained. The field is evaluated at the same physical time and
position on both sides; this is a velocity receiver comparison, not a
constant-reference kinetic future.

The measure and the posterior u(F) are unchanged. In particular RFS4
and RFS5 also hold with any extra factor between zero and one, such
as either squared binary residual or a previously specified output
indicator. No new posterior is fitted on a receiver submeasure.

## 3. The fine horizon sum costs only a logarithm

Suppose on the fixed physical strip containing all t=T-tau,

    int E_B(t)dt <= C_B d_j.                            (RFS6)

Any bounded original-to-natural path factor already present in the
native ledger can be included in C_B; it must be the established SAME
field and SAME law budget. Parametrize tau=tau_* exp(-zeta), with
zeta>=z_0>0. At each fixed zeta, changing variables t=T-tau and
enlarging the T strip to the physical strip gives

    int_(z_0)^M int_T E_N |B(W)-B(V)|^2 dT dzeta
             <= C C_B d_j log(M/z_0).                  (RFS7)

The same bound holds with the absolute reaction multiplier from RFS5.
This is a genuine horizon average; a single time-slice work bound is
not being assumed. If the native classical errors first vanish at
fixed alpha and d_j tends to C alpha, then for M<=c/alpha the right
side is O(alpha log(1/alpha)), hence tends to zero. For every fixed
prefix it vanishes under any established d_j->0 limit.

RFS7 is a square-field replacement statement. It does not by itself
bound a linear cross term against the old posterior, a derivative of
the moving field, or the signed ground reaction. For example,
replacing the squared loss inside D_k also creates a linear term in
B(W)-B(V); that term must be retained and paid by its own Cauchy or
signed-current argument.

## 4. Exact replacement inside the signed ground reaction

Now assume 0<=B<=1 and, for the SAME native field and strip,

    int int g(v)|B(t,x,v)-I|dM_t dt <= C_B d_j.         (RFS8)

Keep the original unrestricted IRA posterior u(F). Write

    D_k[I]=E_N[(W-V).grad log k(W)(I-u(F))^2],
    D_k[B_V]=E_N[(W-V).grad log k(W)(B(t,X,V)-u(F))^2],
    D_k[B_W]=E_N[(W-V).grad log k(W)(B(t,X,W)-u(F))^2]. (RFS9)

These are evaluations of one unchanged experiment; u is not fitted
to B or to a different receiving law. For numbers in [0,1],
the difference of the corresponding squared losses is at most twice
the difference of the predictions in absolute value. Also the full
reference-tail estimate YRS5 gives, uniformly in a and v,

    int K_a(y)|y||grad k(v+y)|dy <= C.                 (RFS10)

Consequently the first replacement has the pointwise time bound

    |D_k[I]-D_k[B_V]|
      <=C zeta^(-1) int g(v)|B(t,x,v)-I|dM_t.

For the second use Cauchy--Schwarz with the absolute reaction measure,
RFS5, and RFS10. If m_g(t)=int g(v)dM_t, then

    |D_k[B_V]-D_k[B_W]|
                   <=C zeta^(-1) sqrt(E_B(t)m_g(t)).   (RFS11)

Assume the usual structural weighted population mass bound. On a
fine prefix tau_f<=tau<=H, let L=log(H/tau_f). For every nonnegative
critical clock omega(T,tau)<=C_omega zeta, horizon averaging and
Cauchy--Schwarz in T therefore give

    int_T int_(tau_f)^H omega
             |D_k[I]-D_k[B_V]| dtau/tau <=C L d_j,

    int_T int_(tau_f)^H omega
             |D_k[B_V]-D_k[B_W]| dtau/tau <=C L sqrt(d_j).
                                                            (RFS12)

The constants include C_B and the fixed strip but not the Gaussian
floor or the fine cutoff except through the displayed L. To verify
the averaging, at each fixed tau change T to t=T-tau; the first
native integral is at most C_B d_j, and the second is at most
sqrt[(int E_B dt)(int m_g dt)]<=C sqrt(d_j). Only then integrate
dtau/tau. The RKR clock zeta exp(-C tau) is covered.

Both replacements vanish at every fixed finite prefix in the native
order. If d_j tends to C alpha after the classical errors are removed,
they also vanish on any chosen growing prefix with
L=o(alpha^(-1/2)); this is only a consequence of RFS12, not permission
to ignore other errors or change the original fine-fidelity budget.
No linearity of that fine budget has been replaced by a power bound.

Thus the signed RKR terminal reaction may be reduced, with an explicit
native-vanishing prefix error, to the SAME field at (t,X,W). The next
step still needs an estimate of that receiver-field reaction; RFS12
does not supply its sign or a bounded risk clock.

## 5. Exact remaining derivative distinction

With W held fixed in a parent-current calculation,

    (partial_t+V.grad_x)B(t,X,W)
        =T_W B(t,X,W)+(V-W).grad_x B(t,X,W).            (RFS13)

Thus a value/square replacement does not supply the instantaneous
receiver transport trace. RTC's signed parent versus receiver
commutator remains present. RFS may be combined with a complete
current that retains that term, the actual source faces, and the
full physical receiving forms. No such closing current is asserted
here, and the exact target remains unresolved.

Exact inputs: IRA v1 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5;
RKP v1 d2e192bdf1acc218c770f314434f07260a7b53a8 for K_a<=C|y|^-d;
YRS v1 35035b6e14077793112b1d2b518ef18bf0f5a2cc for the full-tail
absolute reaction mass bound;
the particular native square-work budget must be cited when RFS6 is
used. The absolute-reaction extension was independently noticed by
/root/covariance_gate after discussion of RFS4.
