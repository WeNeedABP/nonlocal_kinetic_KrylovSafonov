# The physical discounted logarithmic gate for one fixed rational observation

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete physical gate; independent audit requested. The signed
physical current bound remains open. This supplies the exact physical
current that must be matched to RAC's clock-conditional strip estimate.

Use DBP's actual law after its upper q cutoff, with the same initial
law in that reduction, actual independent A births, whole population
mu, fixed transverse source S_tr, and discounted recent population n_h.
Sections RDG1--5 use UNCONDITIONED physical measures. Section RDG6
explicitly retains the same non-A clock as a visible static label and
then averages the conditional entropy and current on that labeled
space. It does not identify them with nonlinear functionals of the
unconditioned mixtures.

## RDG1. Actual populations and the fixed observation

The exact physical equations and cap are

    T mu=c_mu+S_all,
    T n_h=c_nh+(S_tr-n_h)/h,
    h n_h<=mu,       T=partial_t+v.grad_x.                (RDG1)

The recent initial population is zero. Let the transverse source have
spacetime mass L>0 and fixed terminal margin delta_T>0. Then

    integral_0^T mass(n_h(t))dt<=L,
    L-integral_0^T mass(n_h(t))dt<=L exp(-delta_T/h).      (RDG2)

Fix R>0 and the same isotropic rational velocity density as RAC,

    p_R(v)=(d+1)c_d R^3/(R^2+|v|^2)^((d+3)/2).

It has mean zero and covariance R^2 I. First also convolve position
with gamma_e, e>0. Denote the observed old/recent densities by m_e,n_e,
their ratio by r_e, and the source observations by S_e,S_all,e.
The ratio satisfies 0<=r_e<=1/h. Put

    D_(h,e)=integral_0^T integral n_e log r_e.             (RDG3)

There is no velocity observation limit: R stays fixed throughout.

## RDG2. A two-sided collision bound under the existing q cutoff

The relative Hessian of p_R is bounded:
`|D_v^2 p_R|<=C_R p_R`. Its rational moderation gives, for every w,

    |p_R(v+w)+p_R(v-w)-2p_R(v)|
       <=C_R |w|^2 Omega_R(w) p_R(v),                   (RDG4)

where Omega_R is the polynomial from RAC3. This follows by the
second-order Taylor integral and moderation along the segment tw.
The same estimate holds after any common positive base observation.

For every actual endpoint law at q<=q_max, evenness and the bounded
Gaussian tilt give

    E_q[|w|^2 Omega_R(w)]<=C_R q.                        (RDG5)

The constant is uniform over incoming histories: Q/q is structurally
bounded, and all Gaussian moments at q<=q_max are bounded by a
constant times q after extracting the leading |w|^2. Since
`integral_(0,q_max] q nu(dq)<infinity`, symmetrizing the even endpoint
kernel and integrating RDG4 proves, for either positive population f,

    |c_f|<=C_R f_R,       integral c_f=0.                (RDG6)

This proof applies to different conditional old/recent rows because
the estimate holds componentwise before their history mixtures. It
uses the clock-truncated actual law; it is not a false polynomial
tail-moment assertion for an untruncated stable Levy kernel.

The logarithmic collision contribution has the same bound as DLG7:

    integral log r c_n-r c_m
       <=C_R[(1+log(1/h))mass(n)+mass(m)/euler].          (RDG7)

Indeed the negative-log piece is bounded by integral m/euler using
`r log_-(r)<=1/euler`, and the positive-log piece by
mass(n)log(1/h). Positive entropy regularization handles zero ratios;
RDG6 actually bounds both signs of the collision contribution.

## RDG3. The exact physical rational transport current

Let the actual observed spatial fluxes be J_m,J_n. Define

    Z_m=(z p_R(z))*_v (gamma_e*_x mu),
    Z_n=(z p_R(z))*_v (gamma_e*_x n_h).

Direct convolution of original velocity gives

    J_m=v m_e-Z_m,       J_n=v n_e-Z_n.                 (RDG8)

The physical entropy transport production is therefore

    P_(h,e)^R
      =integral_0^T integral (J_n-r_e J_m).grad_x log r_e
      =-integral_0^T integral (Z_n-r_e Z_m).grad_x log r_e. (RDG9)

This is precisely RAC21 at the UNCONDITIONED physical diagonal, with
no residual Gaussian velocity variance. Equivalently, for the Cauchy
density C_R(z)=c_d R/(R^2+|z|^2)^((d+1)/2),

    P_(h,e)^R=R^2 integral_0^T integral
             (grad_v n_C-r_e grad_v m_C).grad_x log r_e,

    m_C=C_R*_v(gamma_e*_x mu),
    n_C=C_R*_v(gamma_e*_x n_h).                         (RDG10)

The Cauchy and rational observations remain distinct in RDG10.

At fixed h,e,R this signed current is absolutely integrable. In fact,
conditional Jensen and the finite variance of the SAME p_R noise give

    integral |Z_n-r Z_m|^2/n
       <=2d R^2[mass(n)+mass(m)/h].                    (RDG11)

For the first square use the new-population noise measure; for the
second use r<=1/h and the old noise measure. The spatial Gaussian
relative Fisher is bounded by its usual inverse-width moment bound.
Cauchy--Schwarz pays RDG9. The observation variance is used here;
the Cauchy representation is not being assigned a finite variance.

## RDG4. Source/death cancellation and the ordered base limit

The positive whole source contributes -integral r S_all<=0. The
recent source and death give

    (1/h)integral S_e(1+log r_e)
                       -(1/h)integral n_e(1+log r_e).

Let D_T,e=integral n_e(T)log r_e(T) and
B_(h,e)^+=integral_0^T integral S_e log_+ r_e. Integrating the
regularized entropy equation, using RDG2 and RDG7, gives exactly

    D_(h,e)<=h P_(h,e)^R+B_(h,e)^+
          +L-integral_0^T mass(n_h(t))dt-h D_T,e
          +h C_R[(1+log(1/h))L
                         +(1/euler)integral_0^T mass(mu_t)dt]. (RDG12)

The source's unit term is canceled against the death mass BEFORE
estimating either term. Also D_T,e>=-mass(mu_T)/euler. The same
regularization as DLG, `(r+delta)log(r+delta)-delta log delta`,
justifies the zero-ratio passage; RDG11 pays the transport passage.

At exact base observation, every accepted source jump has |w|<R_0.
The rational moderation of p_R, together with b<=W_pre/2 and
the fixed A rate, implies the pointwise measure domination

    p_R*_v S_tr<=C_R 1_E (p_R*_v dt mu_t).              (RDG13)

This uses the actual incoming state and its actual accepted endpoint,
whose position is unchanged. No new source is manufactured. The
base carrier E is the same one used in DBP's transverse escape.

For any 0<theta<1, DBP's `N_h(E)<=C h+C exp(-h_0/h)` and Holder
give

    B_(h,0)^+<=C_(R,theta) [N_h(E)]^theta
                                      <=C_(R,theta) h^theta. (RDG14)

For fixed h,R, conditional-expectation approximation under common
position convolution gives D_(h,e)->D_(h,0) as e decreases to zero.
The ratio cap makes r log r bounded on its relevant compact interval.
Likewise B_(h,e)^+->B_(h,0)^+: log_+ is bounded there and the source
is absolutely continuous with respect to the old observed measure
by RDG13. This is an ORDERED limit; no shrinking-neighborhood estimate
for E or simultaneous e/h scaling is introduced.

Writing

    P_h^(R,*)=liminf_(e->0) P_(h,e)^R,

RDG12--14 prove

    D_(h,0)<=h P_h^(R,*)
              +C_R[h^theta+h(1+log(1/h))+exp(-delta_T/h)]. (RDG15)

## RDG5. What the singular-source scenario forces

The DLG/RSE uniform-integrability argument is unchanged by replacing
the fixed Gaussian velocity observation with the fixed positive p_R.
If D_(h,0) stayed bounded on a sequence, its uniformly bounded negative
part would make the relative densities uniformly integrable with
respect to the ONE finite old measure p_R*_v dt mu_t. A weak L1
subsequence would converge to p_R*_v S_tr by the actual narrow
recent-source limit. The bounded exact-base indicator 1_E is an
admissible weak L1 test. DBP's escape gives N_h(E)->0, whereas the
source has mass L>0 on E, a contradiction. Hence

    D_(h,0)->infinity,
    h P_h^(R,*)->infinity.                              (RDG16)

Thus an upper bound P_h^(R,*)<=C_R/h would contradict the same
singular-source scenario. RAC24 is a proved estimate for the matching
TYPE of current but for a fixed-terminal clock-conditional strip.
The following extended-space version avoids falsely identifying a
nonlinear clock-averaged current with the current of averaged measures.

## RDG6. Keep the non-A clock as a visible static label

Let pi(domega) be the law of the COMPLETE non-A clock N_0, on its
canonical Poisson-configuration space. Disintegrate the actual physical
old/recent populations and sources given omega. Keep omega as part
of the observed base, and convolve ONLY x,v. Write m_e^omega,n_e^omega
for these densities, r_e^omega for their ratio, and define

    D_ext(h,e)=integral pi(domega) integral_0^T integral
                                  n_e^omega log r_e^omega,

    P_ext(h,e)=integral pi(domega) P_R^physical(h,e;omega).
                                                               (RDG17)

The current is formed nonlinearly conditional on omega BEFORE this
last integral. This is the same conditioning convention as the
diagonal of RAC. The pointwise cap h n^omega<=m^omega is preserved.

After conditioning on omega, non-A times are known and their physical
endpoint changes are actual jumps, rather than a dt collision operator.
At every such jump the PHYSICAL weights 2-W_s and Z_h(s) are
predictable and unchanged: that event is not an A birth. Fill it by
its actual SDK bridge solely to calculate the observed entropy change,
keeping the fixed product observation gamma_e p_R throughout.
There is NO future covariance decrease, hence no anti-heat term,
and there is NO terminal-Doob current J.

RAC12--16 with theta=0 and J=0 prove

    |Delta H_j^omega|<=C_R q_j N_j^omega,
    N_j^omega=E[Z_h(s_j-)|N_0=omega]<=a_max.             (RDG18)

The bound is independent of e and of the incoming history. It is an
actual entropy change between the two physical endpoints. The whole
old/recent masses are unchanged during that jump, so canonical and
raw entropy differences agree there. Therefore

    integral pi(domega) sum_non-A |Delta H_j^omega|
       <=C_R a_max E S_0(T)<infinity.                   (RDG19)

The infinite-activity passage is justified by finite interval
approximations of the actual bridges and this summable entropy
variation. For fixed e the weak observed state equations also pass
by the centered small-q reconstruction: their smooth velocity tests
have O(q) mean increments. Transport and the finite A/source terms
are retained in that approximation. No unlisted continuous entropy
production is assigned to the physical clock range.

NAC proves that, conditional on omega, A remains a deterministic-rate
Poisson channel with the same actual endpoint kernel. Its predictable
collision term, the positive whole receiver, the accepted recent
receiver, and the discount death are consequently the same physical
terms as RDG1, with their conditional measures. The A collision alone
has RDG6--7's bound; its total constants are uniform in omega.
The old and recent conditional masses are bounded by 2 and a_max.

Rational moderation gives the source domination POINTWISE on this
extended space,

    S_R^omega<=C_R 1_E m_R^omega.                       (RDG20)

Apply Holder after integrating omega, time, and phase together. The
averaged escape is exactly the original physical escape:

    integral pi(domega) N_h^omega(E)=N_h(E)<=C h+o(h).

Thus the extended positive source logarithm is bounded by C h^theta.
No smallness of N_h^omega(E) for each separate clock is assumed. The
source/death mass cancellation and terminal margin also hold after
averaging, because they are linear identities of the physical weights.

The conditional physical entropy balance consists of its dt transport,
A collision/source/death terms, and the exact non-A entropy jumps.
Repeating RDG12 with the signed jump sum retained and then applying
RDG19 yields, uniformly in e,

    D_ext(h,e)<=h P_ext(h,e)+B_ext(h,e)^+
                       +C_R[h(1+log(1/h))+exp(-delta_T/h)]. (RDG21)

The additional jump debit costs only O(h). Initial recent entropy is
zero. Terminal negative entropy is bounded by the conditional old
mass divided by euler, exactly as before.

For fixed h, the common base-observation limit is now taken on the
ONE extended old measure pi(domega) m_R^omega. The ratio cap and
source domination justify the same ordered convergence as RDG4.
Consequently, setting P_ext(h,*)=liminf_(e->0) P_ext(h,e),

    D_ext(h,0)<=h P_ext(h,*)
              +C_R[h^theta+h(1+log(1/h))+exp(-delta_T/h)]. (RDG22)

Finally, the homogeneous perspective n log(n/m) is convex. Forgetting
the clock label is a common observation, so Jensen gives

    D_ext(h,0)>=D_(h,0).                               (RDG23)

The right side tends to infinity by RDG16. Therefore

    h P_ext(h,*)->infinity.                             (RDG24)

This proves a physical diagonal gate on precisely the labeled space
of RAC. It does not equate P_ext with the unconditional current, and
needs no such equality. A signed upper bound P_ext(h,*)<=C_R/h would
already contradict the singular-source scenario.

Thus the clock-mixture mismatch can be removed by retaining the clock
throughout the physical gate. The remaining obligation is a spatially
uniform finite-strip-to-diagonal estimate for that SAME labeled
current. The fixed-terminal weights, future Gaussian covariance, and
terminal source/death terms must remain in that conversion. The exact
unrestricted Holder target is still unresolved.
