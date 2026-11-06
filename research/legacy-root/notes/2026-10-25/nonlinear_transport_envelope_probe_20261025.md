# A nonlinear free-transport envelope passes the monokinetic test

Date: 2026-10-25. Author: `/root/kinetic_abp`.
Status: author-checked auxiliary probe; no general collision inequality,
projected occupation theorem, or target estimate is proved.

## NTE1. An exact bounded one-sided transport envelope

Use APC's adaptive coherence E_delta of a probability law, with positive
spatial convolution at radius delta. Thus 0<=E_delta<=1. Let S_tau be
the free transport pushforward (x,v)->(x+tau v,v). For fixed K>0 define

    F_K(mu)=sup_(tau>=0)[E_delta(S_tau mu)-K tau].    (NTE1.1)

The supremum may be restricted to 0<=tau<=1/K, apart from the harmless
zero endpoint value. It follows immediately that

    0<=E_delta(mu)<=F_K(mu)<=1,
    F_K(S_h mu)<=F_K(mu)+Kh,       h>=0.             (NTE1.2)

Indeed the substitution a=tau+h restricts the supremum to a>=h and
subtracts Kh from its penalty. Consequently the upper right pure
transport derivative of F_K is at most K. This assertion does not require
differentiability or a unique maximizing time.

If a maximizing time tau_* exists, comparison with tau=0 gives

    K tau_*<=1-E_delta(mu).                         (NTE1.3)

The same bound with an added maximizing error holds for approximate
maximizers. This is a nonlinear envelope on the space of laws, not an
instantaneous velocity-concave obstacle envelope.

## NTE2. The collision derivative at a monokinetic point law

Take mu_0=delta_(0,0), the polynomial positive spatial convolution from
FRT, and a constant stable kernel. First retain only a finite jump
cutoff |w|>epsilon, so its velocity collision semigroup is an ordinary
finite-rate jump semigroup P_t^epsilon. For every tau,

    E_delta(S_tau mu_0)=1.

Thus tau=0 is the unique maximizer in NTE1.1. The collision first
variation is

    C_tau(delta)=-2lambda int rho_delta(y) int_(|w|>epsilon)
       [1-psi(w/r(rho_delta(y+tau w)))]
                                      |w|^(-1-sigma)dwdy,

the exact FRT2 formula. It is continuous in tau and bounded for fixed
epsilon and delta. Moreover

    d/dt|_(0+) F_K(P_t^epsilon mu_0)=C_0(delta).      (NTE2.1)

Here are the relevant envelope-differentiation details. The map E_delta
is Lipschitz in total variation, with a constant depending only on psi
and theta. At a positive spatial mass m its differential is the usual
quadratic-over-mass differential, plus

    m (partial_r J_r) r_m dm,
    r_m=-theta r/(1+m).

The latter coefficient has absolute value at most
theta ||z psi'(z)||_infinity. The remaining differential has norm at
most three. The same Lipschitz bound extends to zero spatial mass by
continuity and 0<=mJ<=m. Spatial convolution and free transport do not
increase total variation.

The finite-rate semigroup therefore changes E_delta(S_tau mu_0) by
O(t), uniformly over the compact time interval 0<=tau<=1/K. Any
maximizer, or an o(t)-maximizer, has tau_t=O(t). At the present
monokinetic base the finite-rate first-variation formula is uniform
as tau tends to zero: its receiving densities are translations of the
smooth rho_delta, and the bounded differential above permits dominated
convergence against the finite jump measure. Thus

    E_delta(S_(tau_t) P_t^epsilon mu_0)
          =1+t C_(tau_t)(delta)+o(t).

Using tau=0 gives the lower derivative bound C_0. Using the maximizing
time and discarding its nonpositive penalty gives the upper derivative
bound C_0. This proves NTE2.1. This argument is only for the finite-rate
first variation; it does not assert a global differentiability theorem
for F_K along every rough kinetic law.

If epsilon is below a fixed multiple of delta^theta, the omitted
small jumps lie entirely in the plateau of psi, and C_0 is unchanged.
Stable scaling then gives

    C_0(delta)
      =-c_(psi,sigma,lambda) int rho_delta(x)
                                  r(rho_delta(x))^(-sigma)dx
      asymp -delta^(-theta sigma).                  (NTE2.2)

Thus this nonlinear envelope retains the original monokinetic density
coercivity that bounded positive free-transport averaging loses in FRT.
This is a positive benchmark, not an estimate for arbitrary laws.

## NTE3. The unproved general collision interface

At a general law, the envelope may select a positive freeflight time.
Its collision derivative then involves sheared receiving points
(x+tau_* w,v+w). APC's unsheared same-spatial-base collision estimate
does not apply to that expression. If there are multiple maximizing
times, the upper directional derivative selects the largest active
collision variation; one may not choose a favorable maximizing time
without proof.

There is also a global-population issue. A low-density component whose
coherence increases under free transport can influence the maximizing
time even if a disjoint, narrow, nearly monokinetic component carries
the large density power one wants to control. The latter component's
constant freeflight coherence does not itself force the global maximum
to occur at zero. This is a diagnostic of the missing localization;
no full-class collision counterexample to NTE1.1 is asserted here.

A proof through NTE would require a genuinely new inequality controlling
the active sheared collision variations by the original projected
density and the already paid pressure budget, or a localized envelope
with independently accounted clocks. NTE1.2 and the monokinetic
calculation alone do not supply that inequality. The signed transport
premise AT and the target remain open.
