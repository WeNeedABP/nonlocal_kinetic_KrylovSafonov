# Exact conditional pressure and its surviving refitting term for the stable copy

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary derivation; independent audit requested.
The Fourier coefficient was independently reconstructed by `/root` and
the author. This note concerns the additive reflected copy only, at
1<sigma<2. It makes no unconditional second-moment assumption and no
claim about a heat kernel for the original measurable row.

## CPT1. The conditional innovation has an exact positive pressure density

Normalize the isotropic Levy measure as

    nu(du)=|u|^(-d-sigma)du,
    integral (1-cos(xi dot u))nu(du)=c_(d,sigma)|xi|^sigma.

For amplitude A>0, set a=A c_(d,sigma). The reflected kinetic copy has

    Phi_h(xi,eta)=exp[-a integral_0^h |eta-r xi|^sigma dr].

Let k_h(x,v) be its density and kappa_h(x) its spatial marginal. CVM's
conditional moments give a finite second velocity moment at each x
precisely in the present range sigma>1. Its exact conditional mean is
-c_h x, with c_h=(sigma+1)/(sigma h). Define the innovation-pressure density

    S_h(x)=integral (v+c_h x) tensor (v+c_h x) k_h(x,v)dv.

Then

    S_h(x)= A h^(sigma-1)/[sigma^2(sigma-1)]
                  integral u tensor u kappa_h(x-u) nu(du).    (CPT1.1)

The integral is an ordinary absolutely convergent matrix integral.
At the origin of u, its radial mass has exponent 1-sigma>-1. At infinity
the stable tail of kappa_h gives an integrable radial power
1-d-2sigma<-1. Every integrand is positive semidefinite. Positivity of
kappa_h makes S_h(x) strictly positive definite at every fixed x.

Here is the complete distributional calculation, with Fourier convention
hat f(xi)=integral exp(i xi dot x) f(x)dx. Put

    M_ij(xi)=|xi|^(sigma-2)
                        [delta_ij+(sigma-2) xi_i xi_j/|xi|^2].

Differentiation at eta=0 gives

    -partial_(eta_i eta_j) Phi_h(xi,0)
      =[a sigma h^(sigma-1)/(sigma-1) M_ij(xi)
           -a^2 h^(2sigma) xi_i xi_j |xi|^(2sigma-4)]Phi_h(xi,0).

Meanwhile c_h^2 partial_(xi_i xi_j) Phi_h(xi,0) equals

    [-a(sigma+1)h^(sigma-1)/sigma M_ij(xi)
           +a^2 h^(2sigma) xi_i xi_j |xi|^(2sigma-4)]Phi_h(xi,0).

Regression gives S_h=m_2-c_h^2 x tensor x kappa_h. Its Fourier transform
is therefore the sum of those two displays. The squared-gradient terms
cancel, and

    sigma/(sigma-1)-(sigma+1)/sigma=1/[sigma(sigma-1)].

Consequently

    hat S_h= a h^(sigma-1)/[sigma(sigma-1)]
                                      M(xi)Phi_h(xi,0).        (CPT1.2)

These are legitimate localized second-moment derivatives, not derivatives
of a finite unconditional variance. CVM bounds the second-moment density
by a polynomial in x, so testing in x against a Schwartz function pays
the v^2 integral. On the Fourier side, for sigma>1,
integral_0^h |eta-r xi|^(sigma-2)dr is bounded by
C h^(sigma-1)|xi|^(sigma-2), uniformly in eta, after projection onto xi.
The last power is locally integrable in xi in every d>=1. The other
derivative terms have polynomial growth. This justifies the displayed
distributional differentiations and their agreement with the actual
conditional moment densities.

Finally, distributional differentiation of the Levy exponent gives

    Fourier[u_i u_j nu(du)]
       =partial_(xi_i xi_j)[c_(d,sigma)|xi|^sigma]
       =c_(d,sigma) sigma M_ij(xi).                  (CPT1.3)

One may check CPT1.3 by pairing with a Schwartz test before differentiation:
u_i u_j nu is locally integrable and tempered, and the transformed test
pays its tail. The constant term of 1-cos contributes no second derivative.
Combining CPT1.2--3 proves CPT1.1 with its stated coefficient.

## CPT2. The physical-space tensor is radial rank one before convolution

The inverse multiplier in CPT1.2 is proportional to

                       u tensor u |u|^(-d-sigma).

It is NOT a tensor of the form identity minus a radial projection.
Although this preconvolution kernel has rank one at each nonzero u,
convolution with the positive kappa_h makes the resulting matrix full rank.

Writing a_h=(Ah)^(1/sigma), r_h=h a_h, the trace obeys the two-sided bound

    tr S_h(x) comparable to
       a_h^2 r_h^(-d)(1+|x|/r_h)^(2-d-sigma).        (CPT2.1)

At unit scale this follows by convolving |u|^(2-d-sigma) with the stable
density. For large x, a fixed ball about u=x gives the lower bound.
For the upper bound split |u|<=|x|/2 and its complement. The first piece
costs C|x|^(-d-sigma)|x|^(2-sigma), which is smaller; on the second piece
the decreasing radial weight is at most C|x|^(2-d-sigma), and the density
has mass one. Bounded x are covered by positive continuity and integrability.
Kinetic scaling proves the displayed general form.

Since kappa_h(x) is comparable to
r_h^(-d)(1+|x|/r_h)^(-d-sigma), the conditional innovation variance has
trace comparable to

                a_h^2(1+|x|/r_h)^2.                 (CPT2.2)

It is therefore not uniformly bounded by the typical velocity scale a_h^2.
Rare large spatial-noise outputs have a genuinely large conditional
velocity variance. LVM's observation-local moment statement retains and
pays this feature rather than assuming it away.

## CPT3. A local positive-tensor representation of the copy equation

The same multiplier gives the exact divergence identity

    div S_h=-(sigma+1)/(sigma^2 h^2) x kappa_h(x),
    n_h(x):=integral v k_h(x,v)dv= sigma h div S_h(x).

Thus

    partial_h kappa_h=div n_h= sigma h div div S_h.   (CPT3.1)

Equivalently tau_h(x)=[sigma^2 h^2/(sigma+1)] S_h(x)/kappa_h(x)
is a positive matrix Stein kernel for the spatial stable marginal:

    integral x phi(x)kappa_h(x)dx
       =integral tau_h(x) grad phi(x)kappa_h(x)dx     (CPT3.2)

for compact smooth scalar phi. This is a localized identity; neither
integral of tr S_h over all space nor the unconditional variance is finite.
The factor in CPT3.1 follows directly from CPT1.2 by multiplying by xi:
M(xi)xi=(sigma-1)|xi|^(sigma-2)xi, and from the exact regression n_h.

## CPT4. What a positive-pressure rewrite does and does not cancel

For a fixed latent joint law of X and binary I, let

    p=kappa_h*rho,  q=kappa_h*q_0,  b=q/p,
    R_0=S_h*rho,    R_1=S_h*q_0,

where rho=Law(X) and q_0=E[I delta_X]. Every statement is first localized
in spatial output, so the conditional second moments are legitimate.
Convolving CPT3.1 gives

    partial_h p= sigma h div div R_0,
    partial_h q= sigma h div div R_1.

For a smooth compact spatial cutoff chi, the exact perspective identity is

    -partial_h integral chi b^2 p
      =2 sigma h integral chi
            [grad b^T R_0 grad b-D^2 b:(R_1-bR_0)]
        -sigma h integral
            [D^2 chi:(2bR_1-b^2R_0)
                         +4 grad chi^T(R_1-bR_0)grad b].      (CPT4.1)

All terms here are ordinary finite local integrals. This follows by
integrating D^2(2 chi b):R_1-D^2(chi b^2):R_0 and expanding both Hessians;
the mixed cutoff terms have the displayed coefficient four.

For radius-Q cutoffs with first and second derivatives O(Q^(-1)) and
O(Q^(-2)), CPT2 gives, uniformly over the latent probability prior,

    integral_(|y|<=2Q) tr R_0(y)dy<=C_h Q^(2-sigma), Q>=1.

Indeed its radial upper profile has exponent d+sigma-2>0, so integration
over any translated ball has that bound. Also 0<=R_1<=R_0 in the positive
semidefinite order, and |grad b|<=C/r_h. Thus the total cutoff remainder
in CPT4.1 is at most C_h[Q^(-sigma)+Q^(1-sigma)], which tends to zero
because sigma>1. The global copy information derivative exists with
absolute bound C/h by the bounded stable scale score. Hence

    -partial_h integral b^2 p
      =lim_(Q->infinity) 2 sigma h integral chi_Q
             [grad b^T R_0 grad b-D^2 b:(R_1-bR_0)].            (CPT4.2)

This is a complete SIGNED spatial-cutoff identity. Separate absolute
integrability of its two interior terms is not inferred. Its cutoff
payment is uniform on compact positive-h intervals, not automatically
at h=0.

The Hessian term in CPT4.1--2 is a genuine pressure refitting covariance.
It vanishes for a Gaussian observation whose pressure density is a
constant matrix times its spatial density. For the stable observation
S_h/kappa_h depends strongly on the noise output, as CPT2.2 shows, so
that cancellation is unavailable. Keeping only the positive first term
would generally change the equation. The ordinary nonlocal copy entropy
debit remains positive by its own exact jump formula; its positivity is
not a proof that this Hessian covariance vanishes.

This positive kernel identifies a concrete receiving-pressure interface
for the remaining current. It does not establish the critical 1/h score,
a genuine adjacent-band information decrement, or the target estimate.
