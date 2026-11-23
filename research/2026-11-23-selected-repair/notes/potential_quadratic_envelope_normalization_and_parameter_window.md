# Quadratic-envelope normalization and a conditional growing-penalty window

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **QPW37**.
Status: proved normalization and local metric calculations; a transparent
CONDITIONAL closing window for a stronger current comparison that is NOT
proved here. No new regularity sector is claimed.

## 1. Exact source and notation

Use QSE37, `potential_quadratic_source_envelope_relative_gap_and_current.md`,
`ffc8eb9089f566b50757e9585d72eb0c371b3139`, independently audited at
`acedf701458ca6b2e507e97d2d191b135dff147d` and in the root's QSE/QSL
audit `b94b7ab12602bb7eb92b33a6bbb5edaee28f4014`. Its own actual-law
extension is QSL37, `6a6785bc7c7751d3f270abc2f932e53d56fc5a68`.
The source fields remain `v_i=u_i^alpha`, alpha fixed, with disjoint
supports and the same VSL source constraints. The penalty k in this
note is NOT the original power exponent: `m=2/p`, `c=(k+1)/k`.

At one nonzero slot the literal optimum satisfies

    s+(B/k)s^(m-1)=v,    f=(K(s^m mu)/P)^(1/m),
    C=s^mB=k s(v-s),    pi_eff=2(k+1)(v-s).             (W1)

All estimates in Sections 2-3 apply to the same fixed prior. The
conditional parameter calculation later requires uniform constants
in k and the native field stage; fixed-stage estimates alone do not
supply that hypothesis.

## 2. A maximum principle for the actual optimized source

Let `S=ess sup_mu s` and `V=sup v<=1`. Since f<=S and m>2,
`B>=S^(2-m)` everywhere. Apply W1 along a sequence approaching the
essential supremum. It gives `V>=S+S/k=cS`. Therefore

    ess sup_mu s<=V/c<=1/c.                             (W2)

The canonical representative obeys this bound at every phase, not
only mu-almost everywhere. Indeed B>=c^(m-2), and the strictly
increasing scalar map `x+(B/k)x^(m-1)` is at least one at x=1/c.
As v<=1 its inverse is at most 1/c. A vanished slot has s=0.

Define the normalized source and decision by

    t=c s,     f_t=c f,      0<=t,f_t<=1.

The corresponding Gaussian quantities are exactly
`R_t=c^m R`, `B_t=c^(2-m)B`, `C_t=c^2C`, and `N_t=c^2N_s`.
Their conditional Euler law rho is unchanged. Conditional Holder
also gives a k-independent total material-price bound:

    int pi_eff dmu
       =2c int P R^(p-1) E_base[s^(m-1)]
       <=2c int P f<=2M.                              (W3)

Thus the scalar native forcing can be charged with a constant
independent of k, although a general native action multiplied by
the pointwise price still costs a factor of order k.

## 3. Exact value and normalized-mass identities

For one slot let `U=int v^2`, `E=int(v-t)^2`, and
`Z=Q_k(v)-U`. Source stationarity gives

    Q_k=(k+1)U-k int v t,
    Z=k int v(v-t),
    Z=c(N_s-int s^2)+k E,
    N_t=U+[(k-1)/k]Z-k E>=U-Z/k.                       (W4)

The identities add over the two slots. No pointwise sign of v-t is
asserted; the integral sign in W4 follows from the variational gap.
For k=1, `N_t=U-E` exactly, and the total normalized power mass is
at most the total native baseline U<=M.

One must be careful when combining W4 with a generic one-slot
Gaussian exponential-moment bound. For a single slot GMC37 implies

    int C_t [E_rho exp(lambda p|xi|^2)-1]
                         <=M-N_t+C_(n,lambda)pM.

Its right side is at most `M-U+Z/k+CpM`. In the actual two-color
problem each U_i is about half the full base mass, so summing this
GENERIC bound leaves `2M-sum U_i`, not the native gray mass.
There is no two-color cancellation by this argument alone. The
separate QER37 relative-entropy result supplies the correct
color-aware source comparison; W4 does not replace its proof.

## 4. What a purely local quadratic allocation can and cannot do

At a point with s=f, the second-order Bregman form of
`F_p(s,f)=p s^m f^(2-m)+(1-p)f^2` is exactly

    (m-2)(df-ds)^2+(ds)^2.                              (W5)

The new envelope adds `k(dv-ds)^2`. Suppose a native energy
allowance `R(dv)^2` is also available. Minimizing over dv first
leaves source stiffness

    L=1+kR/(k+R).

Minimization over ds then leaves the decision coefficient
`(m-2)L/(m-2+L)`. Relative to the frozen-source decision metric
`(m-2)(df)^2`, the fraction is

    L/(m-2+L).                                        (W6)

For fixed k,R this is O(p). An order-one fraction requires both
k and R to be of order 1/p or larger. Thus a fixed quadratic
native-energy payment does NOT by itself upgrade BRH to an
order-one copy fraction. This local calculation is a diagnostic
of that simple allocation, not a no-go theorem for all finite-mark
or native current comparisons.

If k and R are comparable and `1<=k<<1/p`, the local fraction is
instead comparable to p k. It suggests, but does not prove, a full
stable coefficient `(p k)^(sigma/2)`. The conditional proposition
below records exactly what such a strengthening would buy.

## 5. An explicit unproved current premise

Let beta=sigma/2 in (0,1), alpha fixed, and `1<=k<=c_0/p`.
Suppose the COMPLETE physical receiving current of the new actual
QSL law, with its original rough row and every receiving mark,
obeys

    P_Q+C_0 k E_native
       >=a_0 (p k)^beta kappa^(sigma-2) V_Q
                                  -C_1 p kappa^sigma M.  (W7)

Here `V_Q=c V_L` is its literal copy Fisher, and
`E_native=sum_i int q(z,w)[v_i(z+Lw)-v_i(z)]^2 dmu dnu`
is the ACTUAL full native energy. Constants a_0,C_0,C_1 must be
positive and uniform in p,k,H and the native classical stage.
They may depend on the fixed structural tuple and alpha. W7 can
be restricted to the declared actual optimizer, but not silently
replaced by a frozen passive or refitted source current.

**W7 is unproved.** In particular W5-W6 are not a proof of W7.
Its native-energy coefficient and its adverse Cp clock are part
of the hypothesis and cannot conceal extra powers of k or 1/p.
The separate source forcing uses W3; the baseline and actual
native energy have their full original ledgers.

## 6. Conditional observer and parameter choice

Choose `eta=p k` and the deterministic covariance

    Gamma(t)=eta A_scale int_t^T (T-r)^(2/sigma-1)L_r L_r^T dr.

Its exact physical inverse covariance and copy are

    kappa^2=K_sigma/(eta A_scale tau^(2/sigma)),
    Copy_Q=-(eta A_scale/2)tau^(2/sigma-1)V_Q,
    K_sigma=2+4/sigma.                                (W8)

W7's positive term becomes
`a_0 K_sigma^(beta-1) eta A_scale^(1-beta)
tau^(2/sigma-1)V_Q`. A sufficiently small fixed A_scale therefore
pays the whole copy with a fixed reserve. The adverse clock is

    C A_scale^(-beta) p^(1-beta) k^(-beta)/tau.         (W9)

Now choose fixed exponents

    0<a<1,       a<b<1-beta+a beta,
    k=p^(-a),    H=p^(-b).                            (W10)

This interval is nonempty since
`1-beta+a beta-a=(1-beta)(1-a)>0`. The native energy debit is
`O(k/H)=O(p^(b-a))`, tending to zero; the scalar forcing and
baseline cost are O(1/H), by W3 and the native ledgers. Honest
entrance defects are chosen small enough at the classical stage
to preserve these weighted bounds.

The coarse observer has Gamma/p proportional to k. Since k>=1,
its saturated power affinity has at least the fixed positive
coarse gap of the original scaled observer. QSE's own coarse
factor is bounded below uniformly for k>=1. The original native
fine proof remains valid with Gamma/p enlarged by k: the physical
noise bound gains at most sqrt(k), so its logarithmic fine-age
cost is

    log(tau_c/tau_f)<=C H log(CH)+C log k.             (W11)

Indeed the native exponent is O(1/H), so the factor k raised to
half that exponent adds only O(log k) to the required logarithmic
age. All Gaussian directions and native position snowflakes are
kept; using sqrt(k) is a safe upper factor for k>=1.

Integrating W9 on this band consequently costs at most

    C p^(1-beta+a beta-b)log(e/p),                     (W12)

which also tends to zero by W10. The restriction `p log H<=1`
holds for small p. Thus the stronger comparison W7 would close
the native endpoints with this NEW joint parameter order.

One first fixes alpha, the structural A_scale, and a,b. One then
chooses p and hence k,H and the fine age, and finally fixes the
native classical stage and constructs the new actual raw law.
This is not the earlier field-stage-before-p route: the current
premise W7 must be uniform in that final native stage. A merely
stage-dependent contact estimate does not justify W12.

## 7. Remaining analytic task

The useful local scale is p k, but a true finite-mark comparison
must keep the QSE receiving square, native energy, original
source feasibility, actual raw selection and all rough Gaussian
row terms. An uncontrolled source-response ratio or a k-dependent
clock could destroy W10. The note proves the arithmetic and
allocation consequences if W7 is established, while explicitly
leaving that complete current inequality open.
