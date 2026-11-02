# The regular tagged stress is the off-endpoint mean pressure

Date: 2026-11-02. Author: /root/signed_current.
Status: consequence of EAF and AGT in their actual replacement-law
scope; the AGT theorem is under independent audit. This identifies a
specific previously centered stress, while keeping the derivative
commutator in the affine-tag equations.

## RTS1. Exact positive-observation quantities

Use ATC's notation at the SAME physical observation:

 c=E V, a=E T, q=1/rho, pi=rho Var V,
 j=rho Cov(T,V), p_T=rho E[T(V-c)^2],
 sigma=pi/D, sigma_T=(p_T+a pi)/(2D).              (RTS1)

Initially take 0<=T<=L. All quantities on the right in RTS1 are
positive-observation quantities; their limits are written below
without epsilon subscripts when there is no ambiguity. The actual
source label satisfies ATC's aligned affine drifts when that system
is used. The algebraic pressure identities themselves do not need
those drift equations.

## RTS2. The regular limiting stress is now identified

At a regular limiting pair, let u be the ordinary graph velocity,
T_a its anchored tag and T_o the other tag. EAF gives

 a_0=E[T|ordinary base], b_0=E_(Q^off)T,
 integral T_a dlambda=a_0 sigma,
                      2 sigma_T=(a_0+b_0)sigma.   (RTS2)

AGT traces the FULL posterior mean a_e to a_0 under regular pressure.
Consequently, as measures on that regular component,

  (a_e pi_e/D_e)dy ->a_0 sigma dy,
  (p_(T,e)/D_e)dy ->b_0 sigma dy,
  [(p_(T,e)-a_e pi_e)/D_e]dy
                              ->(b_0-a_0)sigma dy. (RTS3)

The second and third limits follow from the exact identity in RTS1
and the actual HLS tagged-pressure limit. They are not inferred from
ordinary convergence alone. In particular the stress need not vanish.

Both of its positive pieces are paid:

 |p_T-a pi|/D<=2 sigma_T,
             |b_0-a_0|sigma<=2 sigma_T.           (RTS4)

For the retained actual age tags, SCP gives the corresponding
O(h^(eta-1)) exponential-age or O(h^(eta-1)/log(1/h)) logarithmic-age
variation budget, including its true source-window and endpoint scope.
Fixed-h uncapped ASP labels pass by positive truncation, HLS's
count-pressure tails and the ordinary count/velocity moment bounds.
There is no assertion uniform in an unrelated unbounded tag class.

## RTS3. A velocity-relative vector combination has a finite regular limit

For a cumulative label f, TTC writes the observed chart current as

 K_f=b_f (delta,beta)+j_f(-beta,alpha).

Use b_T=a, b_(TV)=a c+q j and j_(TV)=c j+p_T. The exact combination is

       K_(TV)-c K_T=q j(delta,beta)+p_T(-beta,alpha). (RTS5)

This avoids separating an uncentered tag secant at a small velocity
gap. Under the ordinary graph, the ordinary-mass part of qj=Cov(T,V)
tends to zero by conditional-moment convergence. Its pressure-weighted
part tends to zero by AGT applied to T,V and TV. For bounded T, the
remaining q p_T/D term is at most 2L q pi/D; after chart integration
its mass is at most 2L integral q pi dt dr, which tends to zero by CPP.

On the regular pressure region q=0, alpha=J and beta=uJ. Combining
these facts with RTS3 and the paid velocity tails gives

              K_(TV)-c K_T -> b_0 sigma(-u,1)     (RTS6)

as a finite vector measure on the regular component. Here the symbol
q=0 describes the limiting ordinary pressure region, not a division
by q in the sequence. The pressure-free regular part contributes zero.
For actual uncapped fixed-h labels the same conclusion requires, and
uses, the corresponding HLS and ordinary count/velocity tail payments.

The vector in RTS6 has zero physical time projection, because
grad t=(J,uJ). It records a nonnegative off-endpoint pressure coefficient
in the rank direction. This does not establish a finite boundary for
that current, since a rough ordinary u has been used in its definition.

## RTS4. The exact remaining derivative is not removed

For the actual affine tag, ATC's conservation system is

 a_t+j_m=ell-kappa a,
 (a c+qj)_t+(c j+p_T)_m=ell c-kappa(a c+qj),
 q_t=c_m, c_t=-pi_m.                              (RTS7)

At positive observation its expanded form is

 q j_t+2c_m j+pi a_m+(p_T-a pi)_m=-kappa qj.       (RTS8)

RTS3 identifies the signed stress measure which appears here after
division by D, and RTS6 identifies one velocity-relative vector.
Neither formula permits the separate derivative products c_m j or
a pi_m to pass to the limit. In current notation,

 div(K_(TV)-c K_T)
       =J(g_(TV)-c g_T)-grad c dot K_T.            (RTS9)

For the aligned affine source, the first term has the corresponding
ordinary cancellation. The second is exactly a remaining rough
receiving derivative, not an automatically finite source measure.
Likewise the entropy flux j partial_m log(1+a) has not been bounded.
The stress identification narrows that debt but does not replace it
by the positive pressure or silently set b_0=a_0.

Supporting sources: ATC, `direct_affine_tag_covariance_balance.md`,
8dcd2ae831b128470e1f46d800e37e4482601e64; EAF;
AGT `current_anchored_gaussian_density_trace.md`,
8b6c55d7a2fd5ed2096308d709fbd0d1ab5f6cd1; HLS, CPP and SCP.
