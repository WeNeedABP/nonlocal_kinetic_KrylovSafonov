# Dynamic quantile log-phase energy: exact face flux and an instantaneous barrier

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: auxiliary derivation and explicit comparison obstruction, author
checked; independent review pending. No full-target conclusion is claimed.

This addresses the dynamic, rather than static, cost of equal-mass spatial
reselection. The entropy of the quantile labels is constant, but the
posterior-energy face flux is not zero. Its exact formula is below.

Dependencies: PMS in `phase_area_measure_state_20261025c.md` for the
averaged generator sign, and FRS in
`fractional_rank_supermartingale_20261025b.md` for the precisely scoped
comparison quantity. Use integer beta>=2 and structural N for PMS.
The FRS fractional exponent is denoted alpha in (0,1), to keep the two
exponents distinct. The new derivations themselves are written out.

## QLP1. A smooth finite-partition identity

Work in d=1. Let rho(t,x,v) be a smooth nonnegative forward density
satisfying

    partial_t rho+v partial_x rho=L_t^*rho.

For this identity assume sufficient decay and integrability to justify
the displayed integrations, smooth positive spatial density at every
moving boundary, and conservation of total mass. The claim is initially
in this smooth domain; it does not assert a passage to rough conditional
laws. Set m=int rho dv, j=int v rho dv, u=j/m. Since the velocity
generator conserves mass, partial_t m+partial_x j=0.

Let b_j(t) be quantile boundaries, with fixed masses p_j>0 in cells
I_j(t)=(b_(j-1)(t),b_j(t)). With vanishing far-left flux,

    b_j'=u(t,b_j).                                      (QLP1.1)

Put nu_j=p_j^(-1)1_(I_j)rho dx dv, a probability measure, and fix h>0.
For the smooth positive phase-area test F_h of PSM define

    E_j=integral F_h dnu_j^N,
    H_j(z)=integral F_h(z,z_2,...,z_N)dnu_j^(N-1),
    q_j(z)=H_j(z)/E_j,
    Lcal=sum_j p_j log E_j.                             (QLP1.2)

Let

    A_j=integral [sum_(i=1)^N (T_i+L_i)F_h] dnu_j^N.     (QLP1.3)

Here L_i is the independent one-coordinate generator, at the actual
time and base state. Under the actual own-state approximation and
integer-beta hypotheses of PMS, its averaged sign is A_j<=0.
This is an averaged assertion derived by differentiating PMS1.2 where
the derivatives exist, or by the same convex-tangent argument; it is
not the false pointwise independent-generator sign.

Differentiation of the moving restriction and symmetry of F_h give

    E_j'=A_j+(N/p_j){ int (b_j'-v)H_j(b_j,v)rho(b_j,v)dv
                  -int (b_(j-1)'-v)H_j(b_(j-1),v)
                                             rho(b_(j-1),v)dv }.

Consequently, at an interior face b between cells L and R, the exact
contribution to Lcal' is

    R_b=N int (u_b-v)rho_b(v)[q_L(b,v)-q_R(b,v)]dv.       (QLP1.4)

Summing the faces (and retaining any outer faces) gives the identity

    Lcal'=sum_j p_j A_j/E_j+sum_b R_b.                   (QLP1.5)

No derivative of p_j appears: quantile mass normalization is constant.
That fact does not remove R_b.

For any integrable q and rho_b of mass m_b, direct expansion yields

    int(u_b-v)q(v)rho_b(v)dv
      =-(1/(2m_b)) int int (v-w)(q(v)-q(w))
                                      rho_b(v)rho_b(w)dv dw.

Thus the signed face score is exactly

    R_b= -N/(2m_b) int int (v-w)
          {[q_L(v)-q_R(v)]-[q_L(w)-q_R(w)]}
                                      rho_b(v)rho_b(w)dv dw. (QLP1.6)

The bracket is a difference of two normalized posterior first
variations. Replacing it by zero, or by a fixed-population score without
its posterior denominators, changes the identity.

## QLP2. The multiscale label entropy is fixed, but face flux survives

Inside a fixed quantile parent cell of mass p, split into K equal-mass
children. The conditional label entropy is log K. For a binary refinement
the static PMS inequality gives

    (1/2)(log E_left+log E_right)
           <=log E_parent+(N-1)log 2.                  (QLP2.1)

Summing over a dyadic quantile partition yields the corresponding
(N-1)log K upper selection cost. Its time derivative is zero. The
dynamic derivative of the energies on either side is nevertheless
QLP1.5, with all newly created internal face scores retained.

The exact information identity behind the static bound is useful.
For a probability partition mu=sum_j p_j nu_j, let E be its N-copy
energy, E_j the posterior energies, and

    a_j=p_j^N E_j/E, with sum_j a_j<=1.

Then, whenever all terms are finite,

    sum_j p_j log E_j
       =log E+(N-1)H(p)-sum_j p_j log(p_j/a_j).         (QLP2.2)

The final term is nonnegative relative entropy against a subprobability
(or an ordinary probability after adjoining its missing-mass atom).
Hence even with H(p) fixed, the relative-entropy term can change. A
static selection inequality is not a sign theorem for its time increment.

## QLP3. No uniform instantaneous domination by the global FRS rates

There is a sequence of smooth compactly supported probability densities
rho_K on R_x times R_v, all with the same bounded spatial marginal m,
all supported in a fixed bounded velocity interval, and with K equal-mass
quantile children inside one fixed parent cell, for which at the initial
instant

    sum_(internal b) R_b >= c K,
    |sum_j p_j A_j/E_j|<=C_h,                         (QLP3.1)

while every fixed-population FRS crossing rate (at exponent alpha in
(0,1)) remains bounded independently of K. Its inverse-spread
dissipation is also uniformly bounded when the fixed population M
satisfies M-1>alpha+sigma, as required explicitly in Step 3.
Constants here can depend on the fixed h, beta, N, and the chosen
fixed smooth velocity bumps. Thus this refutes an instantaneous
uniform-in-K comparison of the quantile face flux with those global
fixed-population rates. It does not refute a signed time-integrated
comparison, a comparison with spatially selected FRS populations, or
the target estimate.

### Step 1: exact limiting posterior scores with either derivative sign

For a posterior concentrated at one phase point z_0, E=det(C_h)^(-beta/2).
Adding a receiving point z to N-1 copies of z_0 gives the rank-one scatter

    S=((N-1)/N)(z-z_0)(z-z_0)^T.

The determinant lemma therefore gives its normalized first variation

    q(z)=[1+((N-1)/N)(z-z_0)^T C_h^(-1)(z-z_0)]^(-beta/2).

When the spatial receiving offset tends to zero, this becomes

    g(v-v_0), g(y)=(1+gamma y^2)^(-beta/2),
    gamma=((N-1)/N)(C_h^(-1))_(vv)>0.                 (QLP3.2)

Choose a>0 and Q(v)=g(v-a)-g(v+a). Then

    Q'(0)=2 beta gamma a(1+gamma a^2)^(-beta/2-1)>0.

Also g''(y)>0 whenever y>1/sqrt((beta+1)gamma), so Q'(v)<0
whenever v>a+1/sqrt((beta+1)gamma). Choose a point v_* in this latter
region. By taking h fixed and small first, a and v_* can both be inside
a fixed interior velocity interval, say (-1/2,1/2).

Choose two fixed smooth probability bumps w_0,w_* supported in small
neighborhoods of 0,v_*, respectively, each with positive variance.
There is c_0>0 such that

    Cov_(w_*)(v,Q(v))<=-c_0,
    Cov_(w_0)(v,-Q(v))<=-c_0.                         (QLP3.3)

For example use the pair covariance identity and the strictly negative
derivative of the respective score on the bump's support. These signs
are stable under sufficiently small C1 perturbations of the score.

### Step 2: smooth quantile data realizing all the unfavorable faces

Fix a smooth compactly supported spatial probability density m which
equals a positive constant m_0 on [0,1]. Divide this plateau into K
equal-width intervals, each of mass p=m_0/K. These are equal-mass
quantile children of the fixed parent [0,1]. Take K even.

In the bulk of alternate cells put fixed narrow smooth velocity bumps
near +a and -a. In very thin neighborhoods of the boundaries prescribe
the normalized velocity trace to be w_* when the left/right bulk
ordering is (+a,-a), and w_0 when it is (-a,+a). Use a smooth partition
of unity in x between these normalized velocity laws. This keeps the
spatial marginal exactly m. Choose the total boundary-layer fraction
in each cell to be a fixed sufficiently small number, independently
of K. Outside [0,1], use any fixed smooth compact velocity law and a
smooth spatial cutoff.

As the bulk bumps become narrow and the boundary-layer fraction becomes
small, each cell's normalized measure is close to its bulk point-velocity
law. Its spatial width is 1/K. Since F_h and its receiving-velocity
derivative are bounded and uniformly continuous on the fixed compact
phase region, and E_j is uniformly bounded below there, the normalized
face scores converge in C1 to Q or -Q as appropriate. Choose the bump
width and layer fraction once, then K sufficiently large, so the errors
preserve half the margins in QLP3.3.

At each interior boundary, QLP1.4 now gives

    R_b=-N m_0 Cov_(w_boundary)(v,q_L-q_R)
                                      >=N m_0 c_0/2.

This proves the first inequality in QLP3.1. The two outer parent faces
contribute bounded terms independent of K and can be retained or omitted
as stated. The full independent-generator test F_h and its transport
derivative are bounded on this compact starting region; its stable jump
integral is uniformly bounded as in GPA. Since E_j has a uniform positive
lower bound and sum_j p_j=m_0, the second bound in QLP3.1 follows.

The density rho_K is smooth for each finite K. It may be used as initial
data for the constant full stable kinetic equation, so its instantaneous
forward derivative is meaningful. No claim is made that this oscillatory
family occurs at one fixed positive smoothing age with uniform initial
data; that would be a substantially stronger statement.

### Step 3: the compared global FRS rates stay bounded

Take any fixed sufficiently large population M of iid samples of rho_K,
and put R^2=sum_i |V_i-Vbar|^2. On the fixed bounded velocity support,

    |V_i-V_j|^2/R^(alpha+1)
         <=2 R^(1-alpha)<=C_(M,alpha),              (QLP3.4)

with the value at R=0 set to zero. For every nonnegative normalized
spatial mollifier eta_delta,

    E eta_delta(X_i-X_j)
        =int int eta_delta(x-y)m(x)m(y)dxdy
        <=||m||_infinity.

Therefore

    E sum_(i<j) eta_delta(X_i-X_j)
                    |V_i-V_j|^2/R^(alpha+1)<=C,     (QLP3.5)

uniformly in K and delta. The global velocity marginal is a mixture of
a fixed finite list of smooth bumps, hence has a uniform bounded density
and a fixed compact support. If M-1>alpha+sigma, the elementary volume
bound near the diagonal of R^M gives

    E R^(-alpha-sigma)<=C.                           (QLP3.6)

Indeed the centered velocity subspace has dimension M-1; bounded product
density and radial integration give integrability precisely below that
dimension. M can be increased once to satisfy this in addition to FRS.

Combining QLP3.1 with QLP3.5--6 proves the stated instantaneous barrier.

## QLP4. Exact implications for the continuing research

Equal quantile mass removes the derivative of label Shannon entropy,
but does not remove the signed normalized-posterior score flux QLP1.6.
The face flux can be large and positive at every boundary simultaneously;
unsigned rank monotonicity is not restored by passing to log energy.

The obstruction is specifically instantaneous. If, throughout a time
interval, the measures remain in a fixed compact phase domain and the
frozen generators satisfy uniform bounded-test estimates, the logarithmic
energies and their frozen generator averages are bounded at fixed h.
Integrating QLP1.5 then gives a signed bound independent of K, but with
constants depending on h and generally diverging as h decreases to zero.
Equivalent direct uniform bounds on E_j and A_j/E_j suffice. The compact
initial support in QLP3 does not itself provide these bounds throughout
the constant full-stable evolution, which immediately develops velocity
tails. Rapid initial oscillations in QLP3 can
relax on a time scale shrinking with K, so the example does not show
large integrated signed transport at a fixed positive age.

The meaningful remaining target is therefore a regularization-uniform,
time-integrated estimate for QLP1.6 which uses the evolution of the
posterior scores. Paying the instantaneous magnitude with global FRS
alone is impossible in this smooth finite-partition model. Paying it
with freshly selected local populations requires their membership
charges; those cannot be omitted.

Finally, FRS assumes single-block velocity jumps. PSM's pathwise
supermartingale uses a simultaneous-tail coupling. Both may be used
through their valid averaged measure interfaces, but their pathwise
estimates must not silently be imposed on one common joint process.
