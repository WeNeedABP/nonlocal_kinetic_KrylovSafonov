# Free-reset Duhamel comparison reaches the microscopic flight scale

Date: 2026-10-27. Author: `/root/final_actual_law`.
Status: complete actual-law auxiliary candidate; independent reconstruction
requested. `/root` independently checked the clock-integral calculation
during its derivation. `/root/final_geometry` supplied the cleaner
zero/one/multiple-reset decomposition in FSD4a. The uniform label trace
remains open.

This strengthens FRF and FMCa for Gaussian-observed spatial laws. It keeps
the original stable component in the actual process and uses a free-reset
semigroup only as a backward test. No coefficient is frozen, no future
original motion is conditioned to be independent of the reset clock, and
no density of the actual unsmoothed position is assumed.

## FSD1. Actual law, reference, and quantitative conclusion

Fix 0<sigma<2, d>=1, Lambda<infinity and 0<T<infinity. For q>=1 consider
any actual conservative predictable kinetic law with X'=V, original
increment-even jump density

    0<=K_t(w)<=Lambda |w|^(-d-sigma),

zero symmetric-truncation drift, no continuous velocity martingale, and
genuine receiving resets with deterministic compensator

    q gamma_q(u)du dt,        gamma_q=N(0,q Id).

The original coefficient may depend on the complete actual past and an
immutable initial binary tag I. Let the FREE reference (Xbar,Vbar) have
the same initial tagged law, receiving-reset rate and mark law, and no
original component. It can be coupled using the same resets as in FRF,
but that coupling is not needed for the Duhamel argument.

For independent standard spatial Gaussian G and every deterministic
0<=t<=T, let p_i(t,.) and pbar_i(t,.) be the unnormalized tagged densities
of X_t+rG and Xbar_t+rG, respectively. For 0<r<=1,

    sum_(i=0,1) ||p_i(t,.)-pbar_i(t,.)||_L1
                         <=C_T B_sigma(q,r),                 (FSD1.1)

where the SAME simple bound works for every 0<sigma<2:

    B_sigma(q,r)=q^(-sigma)+q^(-1-sigma)r^(-sigma).       (FSD1.2)

Constants depend only on the displayed
parameters. No initial position or velocity moment is needed for this
comparison; all bounded terminal tests are treated uniformly.

In particular the comparison tends to zero at EVERY fixed observation
scale r_q=q^(-kappa) with

    0<kappa<1+1/sigma.                                  (FSD1.3)

More generally it tends to zero whenever 0<r_q<=1 and

    q^(1+1/sigma) r_q ->infinity.                       (FSD1.4)

Thus the relevant remaining trace scale reaches above the typical original
position excursion during one reset flight, q^(-1-1/sigma). No result is
asserted at or below that endpoint by this bound.

## FSD2. A legitimate free backward test for bounded spatial payoffs

Fix a bounded Borel spatial function phi with ||phi||_infinity<=1 and
write psi_r=phi convolved with the N(0,r^2 Id) density. Let

    u_h(x,v)=E_(x,v)^free psi_r(Xbar_h),       h>=0.

The free generator is

    A_0 f=v.grad_x f
              +q integral [f(x,u)-f(x,v)]gamma_q(u)du.

For each fixed finite q,r, u is bounded, smooth in x,v, and locally C1
in h, and satisfies the classical backward equation partial_h u=A_0 u.
One can verify this by the free piecewise deterministic construction and
its first-step identity. The terminal function has bounded spatial
derivatives of all orders; conditioning on finitely many reset times
gives the same property for u, with velocity derivatives bounded by
C_m h^m r^(-m). The Gaussian receiving marks have all finite moments.
The first-step identity therefore permits differentiation locally in
(h,x,v), even though the transport coefficient v is unbounded.

Along the ACTUAL law, the time-dependent test u_(t-s)(X_s,V_s) has drift
exactly L_(K_s)u_(t-s), since its transport and reset terms cancel its
backward time derivative. After localization, boundedness of u and the
deterministic integrable bound below remove the stopping times. The
resulting local martingale is bounded by a deterministic constant plus
that drift integral, hence is a true martingale. Multiplying by either
initial tag indicator is legitimate. Consequently

    E[1_(I=i) psi_r(X_t)]-E^free[1_(I=i) psi_r(Xbar_t)]
       =E integral_0^t 1_(I=i) L_(K_s)u_(t-s)(X_s,V_s)ds.
                                                               (FSD2.1)

This argument does not require integrability of the raw velocity at
sigma<=1. The potentially unbounded transport expression cancels before
the expectation is taken; only the bounded backward test and the bounded
remaining original-generator drift are used globally.

## FSD3. The full predictable original generator is paid

Condition only inside the FREE reference construction on its reset clock
over a duration h. Let A_0 be its first flight length, equal to h when
there is no reset. Let Q_h be the scalar spatial variance contributed by
the Gaussian receiving marks. Then

    u_h(x,v)=E_clock [(phi convolved with gamma_(r^2+Q_h))
                                             (x+A_0 v)].

Here gamma_b denotes the centered Gaussian density with covariance b Id.
For a Gaussian-smoothed bounded function, its centered second difference
at displacement z is bounded by C min(1,|z|^2/(r^2+Q_h)). Thus increment
evenness, the original stable UPPER bound, and Tonelli imply

    |L_K u_h(x,v)|
       <=C E_clock [A_0^sigma (r^2+Q_h)^(-sigma/2)].      (FSD3.1)

The calculation uses
integral min(1,a^2|w|^2)|w|^(-d-sigma)dw=C_(d,sigma)a^sigma.
It is pointwise uniform in every actual base state and predictable
coefficient. No differentiation or averaging of that coefficient occurs.
For fixed r this bound is at most C h^sigma r^(-sigma), so its time
integral is finite even at h=0, justifying the localization in FSD2.

## FSD4. Clock integration, including the no-future-reset edge

Write J=integral_0^T E_clock[A_0^sigma(r^2+Q_h)^(-sigma/2)]dh.
The NO RESET branch must be kept. Its exact contribution is

    r^(-sigma) integral_0^T exp(-qh)h^sigma dh
                          <=C q^(-1-sigma)r^(-sigma).    (FSD4.1)

If the first reset is at s<h, its density is q exp(-qs), A_0=s, and
the remaining duration is u=h-s. Starting with the fresh receiving
Gaussian, all remaining flight lengths ell_0,...,ell_(N_u) sum to u,
where N_u is Poisson(qu). Their spatial variance is

    Q_u^fresh=q sum_(j=0)^(N_u) ell_j^2
                             >=q u^2/(N_u+1).           (FSD4.2)

The initial remaining flight is INCLUDED in this variance; omitting it
would incorrectly create another zero-variance atom after a reset.
Swapping the s,u integrals and enlarging their nonnegative domain gives

    J_after <=[integral_0^infinity q exp(-qs)s^sigma ds]
                 integral_0^T E(r^2+Q_u^fresh)^(-sigma/2)du
             <=C q^(-sigma) integral_0^T
                         E(r^2+Q_u^fresh)^(-sigma/2)du.  (FSD4.3)

Since sigma/2<1, concavity bounds
E(N_u+1)^(sigma/2)<=(1+qu)^(sigma/2). It follows that

    E(r^2+Q_u^fresh)^(-sigma/2)
      <=min(r^(-sigma),
              q^(-sigma/2)u^(-sigma)(1+qu)^(sigma/2)).   (FSD4.4)

For u>=1/q this is at most C u^(-sigma/2), integrable uniformly on
[1/q,T] because sigma<2. For u<=1/q it is bounded by
C min(r^(-sigma),q^(-sigma/2)u^(-sigma)). Split at u=r/sqrt(q),
when that point lies in the interval. The small-u integral is at most

    sigma<1:   C q^(-1+sigma/2);
    sigma=1:   C q^(-1/2)[1+log_+(q^(-1/2)/r)];
    sigma>1:   C q^(-1/2)r^(1-sigma).                   (FSD4.5)

These bounds also hold when r/sqrt(q)>1/q, by the trivial integrand
bound r^(-sigma). If T<1/q the same enlarged interval bound applies.
Combining these bounds already gives the desired convergence range.
The following sharper organization gives the simple uniform bound in
(FSD1.2), without separating sigma=1.

## FSD4a. Zero, one, and multiple future resets give one all-order bound

The original zero-reset branch is already (FSD4.1). In the fresh process
after its first reset, split N_u=0 and N_u>=1. For N_u=0, discard its
positive Gaussian variance and use its exact Poisson probability:

    integral_0^T E[1_(N_u=0)(r^2+Q_u^fresh)^(-sigma/2)]du
                           <=r^(-sigma)/q.             (FSD4a.1)

Together with the first-reset weight Cq^(-sigma) from (FSD4.3), this
is another Cq^(-1-sigma)r^(-sigma) term. It is precisely the branch
with exactly one future reset, so no remaining zero-variance edge is
silently dropped.

For b=sigma/2 in (0,1), the Poisson moments obey

    E[(N+1)^b 1_(N>=1)] <= C z        if z=qu<=1,
                         <= C z^b    if z=qu>=1.

For small z use (N+1)^b<=N+1<=2N on N>=1 and EN=z. For large z
use concavity, as before. The variance lower bound (FSD4.2) now gives
for the N_u>=1 contribution the integrable bounds

    C q^(1-sigma/2)u^(1-sigma),       0<u<=1/q;
    C u^(-sigma/2),                  u>=1/q.

The first integral is Cq^(-1+sigma/2)<=C, and the second is bounded
by C_T. Both are finite precisely in the required upper range sigma<2.
Multiplying by Cq^(-sigma) in (FSD4.3) proves

    J<=C_T[q^(-sigma)+q^(-1-sigma)r^(-sigma)],           (FSD4a.2)

which is the claimed clean all-order comparison.

## FSD5. Tagged L1 convergence and the enlarged mixing range

Apply the uniform generator estimate in (FSD2.1). For tag i, the error
is at most C P(I=i)J for every bounded Borel phi. Duality yields the
L1 norm of the convolved signed tagged measure. Summing tags proves
(FSD1.1). The same bound applies after integrating any fixed physical
observation interval; the time variable remains revealed exactly.

At r=q^(-kappa), the no-reset edge tends to zero precisely in the asserted
strict range kappa<1+1/sigma, and the other term q^(-sigma) tends to zero.
This proves (FSD1.3). For (FSD1.4), write
r=q^(-1-1/sigma)L_q with L_q->infinity. The edge term is L_q^(-sigma),
so the same simple bound proves convergence without any prescribed rate
for L_q or any fixed power-law observation scale.

Under FRF's additional reference-overlap hypotheses (compact initial
positions, nontrivial fixed tag masses, one finite positive initial
velocity moment, and observation times bounded away from zero), the
free tagged positions converge in L1 to the two initial laws convolved
with N(0,2t Id). Their Gaussian-observed binary risk has a positive
uniform lower bound. Since ab/(a+b) is Lipschitz in the sum norm,
(FSD1.1) transfers this positive lower bound to the ACTUAL law for every
noise sequence covered by (FSD1.4).

## FSD6. What remains unproved

FSD uses the full original predictable component on the actual law and
pays every free-clock branch, especially the final no-reset edge. It is
a stronger observed mixing theorem, not unsmoothed overlap or a trace.

The sufficient FRTC premise can now be weakened further: for each possible
LSP failure law, it would suffice to find q_n->infinity and r_n->0 with
q_n^(1+1/sigma)r_n->infinity and R_(q_n)(r_n)->0. In particular one
law-dependent power exponent kappa<1+1/sigma would suffice. Exact label
visibility at zero noise for each fixed q still does not provide this.
FET and DFP still show why abstract equivalence, reference traces and path
approximation cannot replace an actual-characteristic trace argument.
The unrestricted Holder target remains unresolved.
