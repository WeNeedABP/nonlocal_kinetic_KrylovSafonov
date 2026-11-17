# Actual postbirth crossing killing with the literal source unchanged

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **JKS26**, version 1.
Status: complete trace-free stopping reduction; independent audit requested.
No communication theorem or favorable source sign is claimed.

This removes separated-support jumps along each ACTUAL postbirth
continuation at a paid probability cost. It never estimates their
instantaneous fresh-receiver rate. Ordinary parents and the full literal
product source are unchanged. The full original generator is retained
together with an explicit POSTJUMP receiving sink. The surviving row
alone has no full lower stable bound.

## 1. Same field, law, labels and source inputs

Use NLA v2's actual conservative natural law, original first birth S,
immutable bit I, true constant-rate a_* Student resets, and common
future spatial time-average reward Y. On the pre-reward strip through
T1 the SAME field U satisfies

    U(t,Z_t)=E[Y|F_t],
    |U(t,Z_t)−I|=E[|Y−I| | F_t].                       (JKS1)

Fix 0<a<b<1 and define the symmetric physical crossing indicator

    k(t,x,v,w)=1_{min(U(t,x,v),U(t,x,v+w))<=a,
                  max(U(t,x,v),U(t,x,v+w))>=b}.        (JKS2)

Keep the exact smooth classical stage and every physical mark. Starting
at any actual state (r,z), let kappa_r be the first jump STRICTLY AFTER r
for which k=1. If r itself is a genuine reset, that incoming reset jump
is NOT tested by this new postbirth continuation. Subsequent reset jumps
are tested as part of the complete physical law.

At each finite classical stage the separated gap and the bounded
individual velocity derivative of U make the crossing intensity finite;
equivalently one can use the first such jump of the cadlag bounded
martingale. No uniform derivative bound is used in any estimate below.
The same construction permits a soft killing probability 0<=k<=1
supported on the same separated crossings, with an independent uniform
mark at each selected jump. The hard indicator removes all such jumps
from the surviving continuation.

The native inputs, after unchanged birth averaging, are

    E[(1+N_(T1))|Y−I|]<=C delta,
    int_S^T1 E_(B_t)|U(t,Z)−I|dt <=C delta,             (JKS3)

where B_t is the full literal receiver law of the ordinary actual
parents. The second line is NLA19's exact reset compensation, including
the actual postreset value. No source trace of Gamma U or of k is assumed.

## 2. Conditional killing probability, with no rate estimate

For color I=0, a crossing in JKS2 implies that U has reached at least b
at some time between the start and T1, including the starting value in
the downward-crossing case. Doob's nonnegative-martingale inequality gives

    P_(r,z)(kappa_r<=T1 | I=0)<=U(r,z)/b.

For I=1 apply the same argument to 1−U:

    P_(r,z)(kappa_r<=T1 | I=1)<=(1−U(r,z))/(1−a).

Thus, with C_ab=max(b^(−1),(1−a)^(−1)),

    P_(r,z)(kappa_r<=T1 | I)<=C_ab |U(r,z)−I|.         (JKS4)

The bit is only a parameter in this estimate; the killing rule JKS2
does NOT use it. The continuation and conditional future reward are
the original ones. This estimate controls a future event from the
actual receiving state, not its initial hazard density.

NLA20 also directly gives the corresponding ordinary counted exit
probability from the first birth. The estimates below need only JKS4
and the ordinary/literal receiving inputs in JKS3.

## 3. The exact full-generator-plus-receiving-sink identity

Let Q(t,z,w) be the complete natural receiving row, and write its
canonical compensated velocity generator as

    L_Q phi=b^g dot grad_v phi
        +int[phi(z_w)−phi(z)−1_(|w|<=1)w dot grad_v phi]Q nu(dw),
    z_w=(x,v+w).

Define the positive receiving operator

    K_t phi(z)=int k(t,z,w) phi(z_w)Q(t,z,w)nu(dw),
    C_t(z)=K_t 1(z).                                   (JKS5)

The transition killed at kappa_r is a sub-Markov kernel P^k_(r,t).
For bounded smooth tests vanishing at the cemetery its generator is

    A_t^k phi=A_t phi−K_t phi,
    A_t=v dot grad_x+L_Q.                              (JKS6)

In particular the sink is evaluated at the POSTJUMP receiver z_w.
It is NOT simply the scalar Feynman--Kac operator C_t phi(z).

If one elects to rewrite JKS6 using the residual row Q(1−k), its
canonical drift is

    b_res=b^g−int_(|w|<=1)w k Q nu(dw),

and an additional scalar killing term −C_t phi remains. The integral
is finite at the fixed classical stage. The row Q(1−k) can vanish on
separated crossing marks. No full lower bound or original-even drift
convention is asserted for it. Every later use of the full lower row
must use JKS6 with its receiving sink still present.

For a killed population m^k_t, the positive exit measure is

    E^k(dt,dz')=dt int m^k_t(dz)
                    int k(t,z,w)Q(t,z,w)delta_(z_w)(dz')nu(dw).
                                                               (JKS7)

The forward equation is d m^k=A_t^*m^k dt−E^k, in the weak sense.
At finite stopping/mark truncations this is the ordinary killed jump
formula. Passing to the actual continuation uses nonnegative
compensation for the exit measure and bounded test localization.

## 4. Reset each killing experiment at its OWN birth

Fix one original birth fiber and write c=t−S, 0<=c<=A, S+A<=T1.
Let mu_c and B_c be the ORIGINAL ordinary population and its literal
full product receiver. Keep them unchanged. Define

    mu_c^k=mu_0 P^k_(S,S+c),

    nu_(h,c)^k=e^(−c/h)mu_c^k
       +int_0^c h^(−1)e^(−(c−r)/h)
                          B_r P^k_(S+r,S+c)dr.         (JKS8)

Each true later reset starts a new postbirth killing experiment.
In particular a continuation seeded at a later R is allowed even if
the SAME ordinary path had already been killed when viewed from its
original S. These are selected postbirth continuations, not a single
globally conditioned parent process. That distinction preserves B_r.

The exact path weight on the unchanged ordinary process is

    L_h^k(c)=e^(−c/h)1_{kappa_S>S+c}
       +(a_*h)^(−1)sum_(S<R<=S+c)
          e^(−(S+c−R)/h)1_{kappa_R>S+c}.               (JKS9)

Every indicator in JKS9 is measurable at the CURRENT time S+c.
True reset compensation and the actual conditional postreset future
give JKS8. Pathwise 0<=L_h^k(c)<=L_h(c). Consequently

    0<=nu_(h,c)^k<=nu_(h,c)                             (JKS10)

as colored phase measures. No survival normalization or future tilt
of the physical row is introduced.

Differentiating the actual mild formula gives

    partial_c nu_h^k
       =A_(S+c)^*nu_h^k+h^(−1)(B_c−nu_h^k)−E_(h,c)^k,
    nu_(h,0)^k=mu_0,                                   (JKS11)

where E_h^k is JKS7 with m^k=nu_h^k. The renewal source is EXACTLY
the original B_c. It has not been truncated to good receivers, and the
birth jump itself has not been reclassified as a killing event.

## 5. Pointwise loss, integrated loss and complete exit mass

Let epsilon_S=E_mu_0|U(S,Z)−I| and
epsilon_B(r)=E_(B_r)|U(S+r,Z)−I|. Applying JKS4 separately to
the seed and every receiving start gives the exact domination

    d_h(c):=(nu_(h,c)−nu_(h,c)^k)(1)
       <=C_ab[e^(−c/h)epsilon_S
          +int_0^c h^(−1)e^(−(c−r)/h)epsilon_B(r)dr].  (JKS12)

After the unchanged original-birth averaging, JKS3 yields

    sup_c int d_h(c) beta(dS)<=C_ab delta(1+h^(−1)),
    int beta(dS) int_0^A d_h(c)dc <=C_ab delta,         (JKS13)

with the analogous fixed physical-time statement for ABF's absolute
mixture. The integrated bound is UNIFORM in h: the exponential kernel
has integral at most one, while the seed integral is at most h.

For the complete exit mass, the seed's killing-time measure is weighted
by e^(−c/h)<=1 and has mass at most C_ab epsilon_S. A source born at r
has a killing-time probability measure of total mass at most
C_ab epsilon_B(r); its age weight h^(−1)e^(−a/h) is at most 1/h.
Tonelli therefore gives

    int beta(dS) E_h^k([0,A] times phase)
                      <=C_ab delta(1+h^(−1))
                      <=C_ab' delta/h,    0<h<=1.       (JKS14)

This proof uses only total positive killing-time measures. It makes
no assertion that their age-zero density C_(S+r) under B_r is bounded.
The raw fresh crossing trace can be left entirely unevaluated.

## 6. Faces and exact risk-ledger sign

At the original coarse birth c=0 the killed recent population is
EXACTLY the old product seed. The positive coarse face is unchanged.
At a common later physical coarse time, ABF's pointwise version of
JKS13 gives loss O(delta/h), which tends to zero in the polynomial
schedule. Since the killed measure is a submeasure of the original,
every nonnegative classifier loss on it is no larger. The SAME native
theta_j(t,x) classifier therefore preserves the immutable integrated
fine budget directly. The live error also decreases under JKS10.
No separately fitted field or prior is used to prove this fine face.

Homogeneous optimized bounded-loss risks are Lipschitz under removal
of mass: evaluating each optimizer as a candidate for the other bounds
the difference by the removed mass times the loss bound. This supplies
the stated later coarse comparison without identifying posteriors.
The unnormalized killed populations must remain unnormalized in this
argument.

At a fixed positive floor, the exact full-generator ledger for such a
risk is the ordinary full-Q ledger on nu_h^k, plus its literal source
B, PLUS the postjump exit-loss term on the reversed characteristic
c=L−tau. The sign is positive because the forward population loses
mass. The test in this term is the CURRENT envelope loss evaluated
at the receiving field, velocity and copied output. It is not a sender
loss. For ordinary or matrix Brier losses it is nonnegative and at most
a structural constant. For ODR's signed envelope it is bounded in
absolute value. Hence its complete integrated contribution is at most
C_ab delta/h by JKS14.

This is paid by h=delta^b, b<1. Under JSG's allowed amplification it
costs at most C delta^(1−b−eta), which vanishes since b<1/4 and eta<1/2.
All actual exits are still recorded; deleting this term because the
crossing event is rare would be an incorrect generator identity.

The resulting subpopulations need not have a lower-bound residual row.
The lower stable row is preserved ONLY as the full-Q term in JKS11
with the paid receiving exit measure. No generic regularity or
minorization theorem for Q(1−k) is imported.

## 7. What this does and does not resolve

This gives a legitimate trace-free reduction to postbirth continuations
with no separated-support jumps. It pays whole exit probabilities and
measures, rather than an instantaneous source rate. It does not stop
continuous passages or chains of small jumps through the intermediate
gray range, and it gives no favorable sign to the literal old-parent
source. A further communication argument must use the full generator
and the retained sink, or justify a different common stopping domain.

The basic maximal input is inherited NLA20, and the source/future
chronology is inherited NLA19--22. GSM already uses a common gray stop
for the original folded field. The present contribution is the explicit
postbirth-restarted construction, unchanged ordinary product source,
postjump sink, and its h-uniform mass / delta-over-h exit accounting.
It is not claimed as discovery of the martingale maximal inequality.

Exact sources:

- NLA v2, **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**;
  GSM v2, **56bc611c05c4d75045a0b37a1f0ff2e354fced1a**.
- DCP26 v1, **69f30d2c08fef67dfab53908c2638bd91c4e1ecb**;
  SLB26 v1, **b319dd96843e3b88b2b7b7c7c9c5a86192e7cdbe**.
- ABF26 v1, **f1ebb725e9d97e2bc9a9c39c4abd7c22ba4d00ad**;
  JSG26 v1, **fec603e4fc0bc3c7fea53ef6d10cea0a79d1ff47**;
  ODR26 v1, **2d1c10ac60c728e903f49aee6b989da0b49936c6**.

Challenge suggested retaining separated transitions as killed mass.
The parent requested the exact receiving sink and unchanged-source
chronology. Those identities and the quantitative recent accounting
were derived here. Separate review is required before checked status.
