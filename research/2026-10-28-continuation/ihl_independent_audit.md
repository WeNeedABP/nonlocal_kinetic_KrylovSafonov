# Independent audit of inverse hinge coordinates

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in the stated auxiliary coordinate and integrability
results. The missing boundary/test-class lift remains a missing theorem.

Audited source: `source_inverse_hinge_level_regularities.md`, Git blob
`c57c81e01e7b7d97ff61f9e2ca138944b0cdb23c`.
Dependencies inspected directly: HHE
`1de4c8f8647a7b8537e221f062b397c4116d004d`, PTC
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, IGM
`c4f5847857679ad5cee93c495f144f5ac590925b`, and FCR2
`775a04e4550b65c10e010bb23cd901c08bf592b7`.

## A. Direct inverse calculation

For a nondecreasing absolutely continuous vertical representative of
H, the clipped generalized inverse

    T(h,y)=a+integral_a^b 1_{H(t,y)<h} dt

has D_hT=G_#(dt dy), G(t,y)=(H(t,y),y). The y derivative has the
claimed negative sign: use Psi(s,y)=integral_s^infinity psi(h,y)dh,
so Psi_s=-psi. The ordinary W1,1 chain rule gives

    integral Psi_y(H,y) dy = integral psi(H,y) H_y dy.

Thus D_yT=-G_#(H_y dt dy). Vertical area change gives
G_#(H_t dt dy)=1_Omega dh dy, with no multiplicity, and H_y=0 on
{H_t=0} removes the entire potentially singular part of D_yT. This
proves T_y=-(H_y/H_t)(T,y) on Omega. Plateaus contribute only to
the singular h derivative, not to the y derivative. Clipping at the
two endpoint traces does not add a y boundary measure.

The total variation bound in h is interpreted on a bounded y
interval: its bound is (b-a) times the interval length. All other
claims are local in y and use compactly supported tests there.

## B. The bounded-jump estimate has the required scope

For a law retaining the stable lower bound only on |w|<R, take
delta_*=(R/4)^sigma. The PTC recursion for t<=delta_* uses a final
escape interval delta=2^sigma r^sigma<=t/2. FCR2 chooses marks in
balls of radius eta A centered at +/-A, where A=delta^(1/sigma)
and eta<1/8. Consequently every selected mark has absolute value
less than (9/8)R/4<R. The original selected lower channel exists
unchanged. The large residual suppression likelihood and small
residual bracket use only the original upper stable bound; both
remain valid for a bounded-jump kernel. The concentration recursion
and ratio-band induction therefore apply for all t<=delta_*.

Conditioning at the deterministic time t-min(t,delta_*) gives the
claimed estimate for arbitrary t. No transition density, independence
of a residual process from its selected jumps, or lower bound beyond
R enters this argument. A fixed threshold c is past-known, so the
layer-cake bound gives E|V_t-c|^{-q}<infinity for 0<q<beta, uniformly
on compact positive-time strips. In particular the whole spatial
occupation gives zero mass to b=c.

## C. Exponents and signs

The whole-graph identities are essential. They give

    r=H_t=rho(b-c)^2,  p=H_y=rho(c-b),
    T_y=1/(b-c),       |T_y|^{2+q} r=rho|b-c|^{-q}.

Vertical area change therefore proves the exact L^{2+q} formula.
Since T is bounded and has an absolutely continuous y derivative,
the BV slicing theorem gives W1,2+q regularity in y for almost every
h. This proves no Sobolev regularity of the h derivative.

For div C^+=q_c, C^+=(p_+,-r 1_{p>0}), the weak divergence identity
reads

    integral r 1_{p>0}(phi_y-(p/r)phi_t) = integral phi q_c.

After the inverse change this is exactly IHL3.2, including its sign.
The smooth physical test phi gives an AC composition phi(T(h,y),y)
on almost every h slice, whose derivative is the displayed one.
The pushed full source is an L1 density because q_c vanishes on
the r=0 set. A finite annulus has bounded hinge generator ell_A,
so qtilde_A<=C_A|T_y|^2, proving L^{1+q/2} for that annular source.
This assertion does not claim that the full hinge generator is
uniformly bounded, nor replace the full source by its annular part
in the divergence equation.

## D. Exact limitation

The audited weak identity tests only phi(T(h,y),y) coming from
smooth physical-coordinate phi. It does not test an arbitrary smooth
function of (h,y). Recovering such a test formally requires the
physical test psi(H(t,y),y), whose derivative contains H_t and H_y;
the original L1 current has no paid product rule against this W1,1
test. The pointwise cancellation of the two formal quadratic terms
does not estimate the corresponding smoothing commutator.

If the extension were proved, -D_y1_{T_y<0}=qtilde on the active
inverse domain would make the binary function absolutely continuous
on almost every y slice and hence constant, forcing qtilde=0. The
positive original annular source would then contradict a whole
monokinetic law. The audit establishes the reduction and identifies
that exact unproved obligation; it does not establish the extension,
the whole-graph premise for a spatial binary tag, or the unrestricted
Holder theorem.
