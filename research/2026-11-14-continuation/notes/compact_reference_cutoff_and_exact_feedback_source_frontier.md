# A compact reference cutoff gives an exact feedback-source frontier

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **CRF**, version 1.
Status: positive kernel/source reduction; the feedback population does
not have the required native fine fidelity. No target conclusion.

The terminal-ground hierarchy in a direct TGS augmentation can be
avoided by cutting off the REFERENCE INCREMENT y instead of the absolute
receiver W. This still permits RKP's complete physical-current bound.
Its entire cutoff reaction is dominated by a source observed through
the SAME reference kernel, with a logarithmic convolution gain. An
explicit branching source cancels it, but incurs a power of the fine
logarithm in mass and leaves the native control class. Those costs are
retained exactly below.

## 1. A compact positive reference kernel

Choose one radial nonincreasing phi in C_c^infinity(R^d) such that

    phi=1 on B_1,       phi>0 on B_2,       phi=0 outside B_2,
    0<=phi<=1.

The usual flat smooth cutoff at |y|=2 may be used. Put

    K_a(y)=int_a^infinity p_b(y)db/b,
    kappa_a(y)=K_a(y)phi(y),        l=a^(1/sigma).

Use the same native Student sender ground g. For every frozen original
increment-even row lambda_0<=q(v,w)<=Lambda_0 there are structural
C_0,C_1 such that

    -L_q^v[g(v)kappa_a(W-v)]
       <=C_0 g(v)kappa_a(W-v)
            +(C_1/a)g(v)p_a(W-v)phi(W-v).              (CRF1)

This is the compact-reference version of RKP4. Here is the additional
boundary argument needed beyond RKP; it is not an unproved bounded
logarithmic-derivative assertion for phi.

In |W-v|<=r_0<1/4, phi=1 on all inner tests and on RKP's retained
logarithmic incoming region. Its central and intermediate arguments
are unchanged. For the remaining region bounded away from both zero
and the cutoff boundary, phi has a positive minimum on each resulting
compact annulus. Its derivatives and those of K_a give the RKP
relative estimate L_q(g kappa_a)>=-C g kappa_a there.

Near |y|=2 retain incoming marks w=y-z with |z|<=1/4. Their mark
sizes belong to one fixed annulus, and

    int_(|z|<=1/4) q(v,y-z)g(v+y-z)K_a(z)dz
                  >=c g(v)(1+l)^(-d).                  (CRF2)

This uses the stable lower row and bounded translations of g. On the
annulus around |y|=2, K_a and its first two derivatives are bounded by
C(1+l)^(-d), uniformly in a. The cutoff and all its derivatives vanish
at |y|=2. Split possible negative marks at a sufficiently small FIXED
radius delta. The paired |w|<=delta negative contribution is bounded by

    C g(v)(1+l)^(-d) delta^(2-sigma)
          sup_(||y'|-2|<=2delta)(phi+|grad phi|+|D^2phi|),

which can be made smaller than half CRF2. The outer negative part is
at most C_delta g(v)(1+l)^(-d)phi(y), and tends uniformly to zero at
the boundary. Thus L_q(g kappa_a)>=0 in a fixed boundary neighborhood,
uniformly in a. Outside B_2 the test is zero and its whole incoming
action is nonnegative. This proves CRF1 together with RKP's central
bound. Every incoming mark used here is an actual mark of the frozen
full physical row.

## 2. Exact observation current and cutoff reaction

Let M_t be any positive original population with immutable I, continued
by the original full q law between its specified births. As usual
t=T-tau, a=A tau, z=log(tau_*/tau)>1, and epsilon>0 is fixed along
the characteristic. Observe

    F=X+tau(V+y)+epsilon Z,
    E_N Phi=z^(-1)E_(M_t,Z) int g(V)kappa_(A tau)(y)
                                      h(F)Phi(F,I)dy.     (CRF3)

There is NO absolute terminal weight k(V+y). Only the independent
reference increment y is cut off. The observation still integrates
every physical parent velocity and every subsequent physical mark.
Its mass is bounded by C times the mass of M_t, since

    int kappa_(A tau)(y)dy<=C[1+log_+(1/tau)]<=Cz.        (CRF4)

Let u be the experiment's unrestricted posterior. Define the SAME-u
lower face and the positive cutoff reaction

    L_phi=E_(M_t,Z) int g(V)p_(A tau)(y)phi(y)h(F)
                                             |I-u(F)|^2dy,

    C_phi=E_(M_t,Z) int g(V)K_(A tau)(y)
                        [-y.grad phi(y)]h(F)|I-u(F)|^2dy. (CRF5)

C_phi>=0 is supported in 1<=|y|<=2. Integration by parts is legitimate
because phi is compact and smooth. Using div(yK_a)=sigma p_a gives
the exact risk ledger

    R'=J-S+R/(tau z)
             -(sigma+1)L_phi/(tau z)+C_phi/(tau z).     (CRF6)

The physical receiving shift of RKP now yields exactly

    J=-z^(-1)E_(M_t,Z)int h(X+tau W+epsilon Z)
                   |I-u(X+tau W+epsilon Z)|^2
             L_q^v[g(v)kappa_(A tau)(W-v)]_(v=V)dW.

Consequently CRF1 gives

    J<=C_0 R+(C_1/(A tau z))L_phi.                       (CRF7)

Choose one structural A>=2C_1/(sigma+1). Then at least half of the
lower face remains favorable. Full cutoff passage and the Bayes chain
rule use the same positive-floor Gaussian argument as RKP/SBO. There
is no derivative of q and no velocity cutoff of the physical process.

For the UNCHANGED native M_t, the genuine first-source floor remains
positive: restrict reference y to a compact part of B_1 and use the
positive actual product-birth velocity density. The old sharp fine
classifier also applies. Here y is bounded and the observed displacement
is tau V plus a bounded O(tau) copy and epsilon Z. The endpoint g bounds
the needed positive original velocity moment. Thus CRF3, for that
unchanged native population, has the same constant logarithmic fine
budget as SBO. This assertion is not extended below to a feedback
population.

## 3. The same reference observes a genuine source with a logarithmic gain

Fix a smooth nonnegative even Lebesgue mark density b(w), supported in
B_4 and bounded below by c_b>0 on B_3. Reduce its size once so that

    b(w)dw <= c_res q(v,w)|w|^(-d-sigma)dw

for a fixed reserved c_res<1. This is a genuine state-independent
finite original-even additive channel. Write ell_b=int b(w)dw>0.
Let B_b(M) be its literal receiving source:

    B_b(M)(dx,dV',di)=int M(dx,dV,di)b(V'-V)dV'.          (CRF8)

Observe this source by EXACTLY CRF3, using its receiving velocity V'
as the new sender. Its loss with the SAME predictor u is S_b^phi.
After setting total reference increment y=w+y', its output density
contains the kernel

    H_(a,v)(y)=int b(w)g(v+w)kappa_a(y-w)dw.             (CRF9)

For 1<=|y|<=2, restrict |y'|=|y-w|<=1/4. Then b(w)>=c_b,
g(v+w)>=c g(v), phi(y')=1, and RKP's logarithmic inner mass gives

    H_(A tau,v)(y)>=c z g(v),                 0<tau<=H. (CRF10)

For sufficiently small tau this follows directly from
int_(|y'|<=1/4)K_(A tau)(y')dy>=c log(1/tau)-C_A.
The remaining compact positive-tau interval is covered by the strictly
positive minimum of that integral divided by z. All constants may
depend on the already fixed A,H and b, never on a fine floor.

On the reaction annulus, K_(A tau)(y)[-y.grad phi(y)]<=C uniformly
in tau. Comparing nonnegative output densities, then integrating the
SAME loss h(F)|I-u(F)|^2, proves

    C_phi/(tau z) <= C_fb/(tau z) S_b^phi.               (CRF11)

The factor z in CRF10 is essential: S_b^phi itself includes the
normalization 1/z. CRF11 has no hidden posterior refit, no absolute
terminal-ground mismatch, and no missing far receiver region.

## 4. Exact feedback cancellation and its mass cost

At each FIXED positive floor define a positive original population
M_t^T by the mild equation

    partial_t M^T=A_q^*M^T+B_t^orig
                          +beta(T-t)B_b(M^T),
    beta(tau)=C_fb/(tau z).                              (CRF12)

The original genuine first-source input B_t^orig is unchanged. Every
new child is placed at the actual b-channel receiver and thereafter
follows the SAME original full q law. On a finite-floor interval
beta is bounded, so the positive Volterra/branching construction is
well defined and has finite mass. The new birth time and the component
ancestry are not included in the observation.

Use the ONE posterior of CRF3 for this whole population. The source
term is S=S_orig+beta S_b^phi. CRF11 cancels the entire positive
cutoff reaction at the density/loss level. CRF6--7 therefore give

    R'<=C_0R+R/(tau z)-S_orig
                            -(sigma+1)L_phi/(2tau z).   (CRF13)

This is a valid full current inequality for the explicitly constructed
feedback source. It is not yet a native closing experiment.

The obstruction can be calculated rather than concealed. The original
total source rate of b is the CONSTANT ell_b. After the original birth
strip has ended, the total mass m_T(tau) solves

    m_T'=-ell_b beta(tau)m_T,
    m_T(tau)=c_T z(tau)^kappa,
    kappa=ell_b C_fb>0.                                 (CRF14)

Thus normalization by this mass changes the positive risk clock to

    C_0+(1+kappa)/(tau z).                              (CRF15)

Its forced lower floor would be proportional to z^(-1-kappa), whose
integral in dz is finite. The original constant native fine budget
cannot simply be invoked for the unnormalized mass z^kappa.

More fundamentally, normalization of the branching construction gives
an additional original jump coefficient beta(tau)b(w)/nu(w). This
coefficient is unbounded as tau decreases to zero; it is not contained
in the fixed NGB/NCG control ball or the target's fixed ellipticity
tuple. A representation by true receiving sources and unchanged
descendant segments does not prove native immutable-bit fidelity for
the whole feedback family. At a fixed floor all coefficients are finite,
but the required fine-range uniformity is missing.

Adding only one accumulated child population cancels the original
reaction and leaves the child's own reaction. CRF11 can iterate it,
but doing so is precisely CRF12 and incurs CRF14. One must not drop
that mass/current cost or claim a one-cohort closure.

## 5. Usable conclusion and remaining action

CRF1 and CRF11 establish a same-kernel source realization without an
absolute terminal-ground hierarchy. CRF13 identifies exactly what a
feedback cancellation would accomplish, and CRF14--15 identify why
that construction alone does not resolve the target.

A further native argument would have to pay this source action while
avoiding the power-log mass growth, or prove a stronger fine estimate
for this precise feedback family together with its unchanged-label
chronology. None is supplied here. This is not a counterexample to
the target or to any signed native prefix gate.

Exact dependencies: RKP v1 d2e192bdf1acc218c770f314434f07260a7b53a8;
SBO v1 788fb00422363ef647e102acf5cb263df3f57cf8; TGS v1
68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5; the NGB/NCG control and
native order bound in those notes. All compact-kernel and feedback
calculations needed for this reduction are displayed above.
